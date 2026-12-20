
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


class RetrievalPipeline:
    """
    Complete hybrid retrieval pipeline for YouTube transcripts.

    Query transformation
        -> FAISS MMR
        -> BM25
        -> RRF
        -> FlashRank
    """

    def __init__(
        self,
        video_id: str,
        vector_k: int = 5,
        keyword_k: int = 5,
        final_k: int = 5
    ):

        self.video_id = video_id
        self.vector_k = vector_k
        self.keyword_k = keyword_k
        self.final_k = final_k

        project_root = Path(__file__).resolve().parents[3]

        self.transcript_path = (
            project_root
            / "data"
            / "transcripts"
            / f"{video_id}.json"
        )

        if not self.transcript_path.exists():
            raise FileNotFoundError(
                f"Transcript not found: {self.transcript_path}"
            )

        self.index_name = f"youtube_{video_id}"

        # Load transcript and rebuild the same chunks used by FAISS.
        self.document_builder = TranscriptDocumentBuilder()

        transcript_data = self.document_builder.load_transcript(
            self.transcript_path
        )

        if transcript_data["metadata"]["video_id"] != video_id:
            raise ValueError("Transcript video ID does not match.")

        document = self.document_builder.build_document(
            transcript_data
        )

        self.chunker = TranscriptChunker(
            chunk_size=1000,
            chunk_overlap=150
        )

        self.documents = self.chunker.split_document(
            document,
            transcript_data["segments"]
        )

        if not self.documents:
            raise ValueError("No transcript chunks were generated.")

        # Query processing.
        self.query_rewriter = QueryRewriter()
        self.multi_query = MultiQueryGenerator(num_queries=3)

        # Semantic retrieval.
        self.vector_retriever = VectorRetriever(
            self.index_name
        )

        # Keyword retrieval.
        self.keyword_retriever = KeywordRetriever(
            self.documents,
            k=keyword_k
        )

        # Hybrid fusion.
        self.hybrid_retriever = HybridRetriever(
            rrf_constant=60
        )

        # Final reranking.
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
            raise ValueError("Question cannot be empty.")

        # STEP 1: Rewrite question.
        rewritten_query = self.query_rewriter.rewrite(question)

        # STEP 2: Generate alternative queries.
        generated_queries = self.multi_query.generate_queries(
            rewritten_query
        )

        search_queries = self._unique_queries(
            [question, rewritten_query, *generated_queries]
        )

        # STEP 3: Run FAISS and BM25 for every query.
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

        # STEP 4: Combine results using RRF.
        hybrid_results = self.hybrid_retriever.fuse(
            all_results
        )

        # STEP 5: Rerank using the original question.
        final_documents = self.reranker.rerank(
            query=question,
            documents=hybrid_results,
            top_n=self.final_k
        )

        return {
            "original_query": question,
            "rewritten_query": rewritten_query,
            "search_queries": search_queries,
            "candidate_count": len(hybrid_results),
            "documents": final_documents
        }
