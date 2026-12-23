
from pathlib import Path

from langchain_core.documents import Document

from backend.app.indexing.document_builder import (
    TranscriptDocumentBuilder
)
from backend.app.indexing.chunking import TranscriptChunker

from backend.app.retrieval.query_rewriter import QueryRewriter
from backend.app.retrieval.multi_query import MultiQueryGenerator
from backend.app.retrieval.vector_retriever import VectorRetriever
from backend.app.retrieval.keyword_retriever import KeywordRetriever
from backend.app.retrieval.hybrid_retriever import HybridRetriever
from backend.app.retrieval.reranker import FlashRankReranker

from backend.app.services.knowledge_base_storage import (
    KnowledgeBaseStorage
)


class KnowledgeBaseRetrievalPipeline:
    """
    Hybrid retrieval across all videos in one knowledge base.

    Query transformation
        -> FAISS MMR
        -> BM25
        -> RRF
        -> FlashRank
    """

    def __init__(
        self,
        knowledge_base_id: str,
        vector_k: int = 5,
        keyword_k: int = 5,
        final_k: int = 5
    ):
        self.knowledge_base_id = knowledge_base_id
        self.vector_k = vector_k
        self.keyword_k = keyword_k
        self.final_k = final_k

        self.storage = KnowledgeBaseStorage()

        # Validate knowledge base and load its video manifest.
        self.storage.get_knowledge_base(knowledge_base_id)

        videos = self.storage.get_videos(knowledge_base_id)

        if not videos:
            raise ValueError(
                "This knowledge base does not contain any videos."
            )

        project_root = Path(__file__).resolve().parents[3]

        self.transcript_directory = (
            project_root / "data" / "transcripts"
        )

        self.document_builder = TranscriptDocumentBuilder()

        self.chunker = TranscriptChunker(
            chunk_size=1000,
            chunk_overlap=150
        )

        # Load chunks from every video in this knowledge base.
        self.documents = []

        for video in videos:
            video_id = video["video_id"]

            transcript_path = (
                self.transcript_directory / f"{video_id}.json"
            )

            if not transcript_path.is_file():
                raise FileNotFoundError(
                    f"Transcript not found for video: {video_id}"
                )

            transcript_data = (
                self.document_builder.load_transcript(
                    transcript_path
                )
            )

            if transcript_data["metadata"]["video_id"] != video_id:
                raise ValueError(
                    f"Transcript video ID mismatch: {video_id}"
                )

            document = self.document_builder.build_document(
                transcript_data
            )

            document.metadata["video_title"] = (
                video.get("video_title") or video_id
            )

            chunks = self.chunker.split_document(
                document,
                transcript_data["segments"]
            )

            if not chunks:
                raise ValueError(
                    f"No chunks generated for video: {video_id}"
                )

            self.documents.extend(chunks)

        if not self.documents:
            raise ValueError(
                "No transcript chunks found in this knowledge base."
            )

        # Shared knowledge-base FAISS index.
        self.index_name = f"kb_{knowledge_base_id}"

        self.vector_retriever = VectorRetriever(
            self.index_name
        )

        # BM25 searches chunks from every video.
        self.keyword_retriever = KeywordRetriever(
            self.documents,
            k=keyword_k
        )

        self.query_rewriter = QueryRewriter()

        self.multi_query = MultiQueryGenerator(
            num_queries=3
        )

        self.hybrid_retriever = HybridRetriever(
            rrf_constant=60
        )

        self.reranker = FlashRankReranker()

    @staticmethod
    def _unique_queries(queries: list[str]) -> list[str]:

        unique = []
        seen = set()

        for query in queries:
            cleaned = query.strip()

            if cleaned and cleaned.lower() not in seen:
                unique.append(cleaned)
                seen.add(cleaned.lower())

        return unique

    def retrieve(self, question: str) -> dict:

        if not question or not question.strip():
            raise ValueError(
                "Question cannot be empty."
            )

        rewritten_query = self.query_rewriter.rewrite(
            question
        )

        generated_queries = self.multi_query.generate_queries(
            rewritten_query
        )

        search_queries = self._unique_queries(
            [
                question,
                rewritten_query,
                *generated_queries
            ]
        )

        all_results = []

        for query in search_queries:

            vector_results = self.vector_retriever.retrieve(
                query=query,
                k=self.vector_k,
                fetch_k=15
            )

            keyword_results = self.keyword_retriever.retrieve(
                query
            )

            all_results.append(vector_results)
            all_results.append(keyword_results)

        hybrid_results = self.hybrid_retriever.fuse(
            all_results
        )

        final_documents = self.reranker.rerank(
            query=question,
            documents=hybrid_results,
            top_n=self.final_k
        )

        return {
            "knowledge_base_id": self.knowledge_base_id,
            "original_query": question,
            "rewritten_query": rewritten_query,
            "search_queries": search_queries,
            "candidate_count": len(hybrid_results),
            "documents": final_documents
        }
