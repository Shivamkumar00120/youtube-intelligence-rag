
import math


def precision_at_k(retrieved_ids, relevant_ids, k=5):

    if k <= 0:
        return 0.0

    top_k = retrieved_ids[:k]

    if not top_k:
        return 0.0

    relevant = set(relevant_ids)

    hits = sum(
        1 for chunk_id in top_k
        if chunk_id in relevant
    )

    return hits / k


def recall_at_k(retrieved_ids, relevant_ids, k=5):

    relevant = set(relevant_ids)

    if not relevant:
        return 0.0

    top_k = retrieved_ids[:k]

    hits = sum(
        1 for chunk_id in top_k
        if chunk_id in relevant
    )

    return hits / len(relevant)


def mean_reciprocal_rank(retrieved_ids, relevant_ids):

    relevant = set(relevant_ids)

    for rank, chunk_id in enumerate(retrieved_ids, start=1):

        if chunk_id in relevant:
            return 1.0 / rank

    return 0.0


def ndcg_at_k(retrieved_ids, relevant_ids, k=5):

    relevant = set(relevant_ids)

    if not relevant or k <= 0:
        return 0.0

    dcg = 0.0

    for rank, chunk_id in enumerate(retrieved_ids[:k], start=1):

        relevance = 1 if chunk_id in relevant else 0

        dcg += relevance / math.log2(rank + 1)

    ideal_hits = min(len(relevant), k)

    idcg = sum(
        1 / math.log2(rank + 1)
        for rank in range(1, ideal_hits + 1)
    )

    return dcg / idcg if idcg else 0.0


def calculate_retrieval_metrics(
    retrieved_ids,
    relevant_ids,
    k=5
):

    return {
        f"precision@{k}": precision_at_k(
            retrieved_ids, relevant_ids, k
        ),
        f"recall@{k}": recall_at_k(
            retrieved_ids, relevant_ids, k
        ),
        "mrr": mean_reciprocal_rank(
            retrieved_ids, relevant_ids
        ),
        f"ndcg@{k}": ndcg_at_k(
            retrieved_ids, relevant_ids, k
        ),
    }
