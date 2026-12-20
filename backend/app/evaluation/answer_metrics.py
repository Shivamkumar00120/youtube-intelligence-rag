
import re
from collections import Counter


def normalize_text(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]", " ", text)

    return text.split()


def answer_f1_score(predicted_answer, reference_answer):

    predicted_tokens = normalize_text(predicted_answer)
    reference_tokens = normalize_text(reference_answer)

    if not predicted_tokens or not reference_tokens:
        return 0.0

    predicted_counts = Counter(predicted_tokens)
    reference_counts = Counter(reference_tokens)

    common = predicted_counts & reference_counts

    overlap = sum(common.values())

    if overlap == 0:
        return 0.0

    precision = overlap / len(predicted_tokens)
    recall = overlap / len(reference_tokens)

    return (
        2 * precision * recall / (precision + recall)
    )


def calculate_answer_metrics(predicted_answer, reference_answer):

    return {
        "answer_f1": answer_f1_score(
            predicted_answer,
            reference_answer
        )
    }
