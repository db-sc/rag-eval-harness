"""Retrieval metrics. A hit means a retrieved chunk comes from the expected document."""


def recall_at_k(retrieved_doc_ids: list[str], expected: str, k: int) -> float:
    return 1.0 if expected in retrieved_doc_ids[:k] else 0.0


def reciprocal_rank(retrieved_doc_ids: list[str], expected: str) -> float:
    for rank, doc_id in enumerate(retrieved_doc_ids, start=1):
        if doc_id == expected:
            return 1.0 / rank
    return 0.0
