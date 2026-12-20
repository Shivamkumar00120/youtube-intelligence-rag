import time
from backend.app.retrieval.retrieval_pipeline import RetrievalPipeline
from backend.app.generation.generation_pipeline import GenerationPipeline
from backend.app.evaluation.metrics import (
    calculate_retrieval_metrics
)
from backend.app.evaluation.answer_metrics import (
    calculate_answer_metrics
)
from backend.app.evaluation.citation_metrics import (
    calculate_citation_metrics
)
class EvaluationRunner:
    def __init__(self, k=5):

        self.k = k
        self.generation_pipeline = GenerationPipeline()
    def extract_documents(self, retrieval_result):

        if isinstance(retrieval_result, list):
            return retrieval_result
        if isinstance(retrieval_result, dict):

            documents = retrieval_result.get("documents")
            if documents is not None:
                return documents
        raise ValueError(
            "Unexpected retrieval result format."
        )
    def evaluate_sample(self, sample):
        question = sample["question"]
        video_id = sample["video_id"]

        reference_answer = sample["reference_answer"]
        relevant_chunk_ids = sample["relevant_chunk_ids"]

        # 1. Retrieval evaluation
        retrieval_pipeline = RetrievalPipeline(video_id)
        retrieval_start = time.perf_counter()
        retrieval_result = retrieval_pipeline.retrieve(
            question
        )
        retrieval_latency = (
            time.perf_counter() - retrieval_start
        )
        documents = self.extract_documents(retrieval_result)
        retrieved_ids = [
            str(document.metadata.get("chunk_id"))
            for document in documents
            if document.metadata.get("chunk_id") is not None
        ]
        retrieval_metrics = calculate_retrieval_metrics(
            retrieved_ids=retrieved_ids,
            relevant_ids=[
                str(chunk_id)
                for chunk_id in relevant_chunk_ids
            ],
            k=self.k,
        )
        # 2. Answer generation
        generation_start = time.perf_counter()
        result = self.generation_pipeline.generate_answer(
            question=question,
            documents=documents,
        )
        generation_latency = (
            time.perf_counter() - generation_start
        )
        predicted_answer = result["answer"]

        # 3. Answer evaluation-

        answer_metrics = calculate_answer_metrics(
            predicted_answer,
            reference_answer,
        )
        # 4. Citation evaluation

        source_documents = documents[:6]
        all_sources = [
            {
                "source_id": f"S{index}"
            }
            for index, _ in enumerate(
                source_documents,
                start=1
            )
        ]
        citation_metrics = calculate_citation_metrics(
            answer=predicted_answer,
            citations=result.get("citations", []),
            sources=all_sources,
        )
        return {
            "question": question,
            "retrieval": retrieval_metrics,
            "answer": answer_metrics,
            "citation": citation_metrics,
            "performance": {
                "retrieval_latency_seconds": round(
                    retrieval_latency, 3
                ),
                "generation_latency_seconds": round(
                    generation_latency, 3
                ),
            },
            "generated_answer": predicted_answer,
            "status": result.get("status"),
        }
    def evaluate_dataset(self, dataset):
        results = []
        for index, sample in enumerate(dataset, start=1):
            print(
                f"\nEvaluating sample {index}/{len(dataset)}"
            )
            result = self.evaluate_sample(sample)
            results.append(result)
        return results
