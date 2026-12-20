
from backend.app.retrieval.retrieval_pipeline import RetrievalPipeline

from backend.app.generation.generation_pipeline import (
    GenerationPipeline
)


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

        # Step 1: Initialize retrieval.
        retrieval_pipeline = RetrievalPipeline(video_id)

        # Step 2: Retrieve relevant transcript chunks.
        retrieval_result = retrieval_pipeline.retrieve(
            question
        )

        documents = self.get_documents(retrieval_result)

        # Step 3: Generate grounded answer.
        result = self.generation_pipeline.generate_answer(
            question=question,
            documents=documents
        )

        # Step 4: Return structured response.
        return {
            "video_id": video_id,
            "question": question,
            "answer": result["answer"],
            "citations": result.get("citations", []),
            "status": result.get("status", "success")
        }
