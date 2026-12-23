
from backend.app.retrieval.retrieval_pipeline import RetrievalPipeline
from backend.app.retrieval.knowledge_base_retrieval_pipeline import (
    KnowledgeBaseRetrievalPipeline
)
from backend.app.generation.generation_pipeline import GenerationPipeline


class RAGService:

    def __init__(self):
        self.generation_pipeline = GenerationPipeline()

    def get_documents(self, retrieval_result):

        if isinstance(retrieval_result, list):
            return retrieval_result

        if isinstance(retrieval_result, dict):
            documents = retrieval_result.get("documents")

            if documents is not None:
                return documents

        raise ValueError(
            "Unexpected retrieval result format."
        )

    def ask_question(
        self,
        video_id: str,
        question: str
    ) -> dict:
        """
        Existing single-video question-answering method.
        """

        retrieval_pipeline = RetrievalPipeline(video_id)

        retrieval_result = retrieval_pipeline.retrieve(
            question
        )

        documents = self.get_documents(
            retrieval_result
        )

        result = self.generation_pipeline.generate_answer(
            question=question,
            documents=documents
        )

        return {
            "video_id": video_id,
            "question": question,
            "answer": result["answer"],
            "citations": result.get("citations", []),
            "status": result.get("status", "success")
        }

    def ask_knowledge_base_question(
        self,
        knowledge_base_id: str,
        question: str
    ) -> dict:
        """
        Answer questions using all videos in a knowledge base.
        """

        retrieval_pipeline = KnowledgeBaseRetrievalPipeline(
            knowledge_base_id=knowledge_base_id
        )

        retrieval_result = retrieval_pipeline.retrieve(
            question
        )

        documents = self.get_documents(
            retrieval_result
        )

        result = self.generation_pipeline.generate_answer(
            question=question,
            documents=documents
        )

        return {
            "knowledge_base_id": knowledge_base_id,
            "question": question,
            "answer": result["answer"],
            "citations": result.get("citations", []),
            "status": result.get("status", "success")
        }
