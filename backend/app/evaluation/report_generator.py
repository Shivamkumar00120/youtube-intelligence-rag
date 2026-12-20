
import json
from pathlib import Path
from datetime import datetime


class ReportGenerator:

    def generate_report(self, results):

        if not results:
            raise ValueError("No evaluation results available.")

        def average(section, metric):

            values = [
                result[section][metric]
                for result in results
            ]

            return sum(values) / len(values)

        summary = {
            "total_questions": len(results),

            "retrieval": {
                "precision@5": average(
                    "retrieval", "precision@5"
                ),
                "recall@5": average(
                    "retrieval", "recall@5"
                ),
                "mrr": average(
                    "retrieval", "mrr"
                ),
                "ndcg@5": average(
                    "retrieval", "ndcg@5"
                ),
            },

            "answer": {
                "average_answer_f1": average(
                    "answer", "answer_f1"
                )
            },

            "citation": {
                "average_citation_validity": average(
                    "citation", "citation_validity"
                ),
                "average_citation_coverage": average(
                    "citation", "citation_coverage"
                )
            },

            "performance": {
                "average_retrieval_latency_seconds": average(
                    "performance",
                    "retrieval_latency_seconds"
                ),
                "average_generation_latency_seconds": average(
                    "performance",
                    "generation_latency_seconds"
                )
            }
        }

        report = {
            "generated_at": datetime.now().isoformat(),
            "summary": summary,
            "individual_results": results,
        }

        output_dir = Path("data/evaluation")
        output_dir.mkdir(parents=True, exist_ok=True)

        output_path = output_dir / "evaluation_report.json"

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4, ensure_ascii=False)

        print(f"\nEvaluation report saved: {output_path}")

        return summary
