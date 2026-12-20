
import json
from pathlib import Path

from backend.app.evaluation.evaluation_runner import EvaluationRunner
from backend.app.evaluation.report_generator import ReportGenerator


def main():

    print("\n" + "=" * 60)
    print("YOUTUBE INTELLIGENCE - PHASE 6 EVALUATION")
    print("=" * 60)

    dataset_path = Path(
        "data/evaluation/evaluation_dataset.json"
    )

    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {dataset_path}"
        )

    with open(
        dataset_path,
        "r",
        encoding="utf-8"
    ) as file:

        dataset = json.load(file)

    if not dataset:
        raise ValueError("Evaluation dataset is empty.")

    for sample in dataset:

        if "REPLACE_WITH_ACTUAL_CHUNK_ID" in sample.get(
            "relevant_chunk_ids", []
        ):
            raise ValueError(
                "Replace placeholder chunk IDs with actual IDs."
            )

    runner = EvaluationRunner(k=5)

    results = runner.evaluate_dataset(dataset)

    report_generator = ReportGenerator()

    summary = report_generator.generate_report(results)

    print("\n" + "=" * 60)
    print("FINAL EVALUATION SUMMARY")
    print("=" * 60)

    print(json.dumps(summary, indent=4))

    print("\nPHASE 6 EVALUATION FINISHED")


if __name__ == "__main__":
    main()