from rag_eval.chunking import chunk_words
from rag_eval.metrics import recall_at_k, reciprocal_rank
from rag_eval.retrieval import BM25, TfIdf
from rag_eval.__main__ import main


def test_chunk_overlap():
    text = " ".join(str(i) for i in range(10))
    chunks = chunk_words("d", text, size=4, overlap=2)
    assert [c.text for c in chunks] == ["0 1 2 3", "2 3 4 5", "4 5 6 7", "6 7 8 9"]


def test_metrics():
    assert recall_at_k(["a", "b", "c"], "b", 2) == 1.0
    assert recall_at_k(["a", "b", "c"], "c", 2) == 0.0
    assert reciprocal_rank(["a", "b", "c"], "c") == 1 / 3
    assert reciprocal_rank(["a"], "z") == 0.0


def test_retrievers_find_obvious_doc():
    chunks = chunk_words("kafka", "kafka log partitions offsets replay", 10, 0) + \
             chunk_words("rabbit", "rabbitmq queue exchange acknowledge worker", 10, 0)
    for cls in (BM25, TfIdf):
        assert cls(chunks).search("replay offsets", 1)[0].doc_id == "kafka"


def test_cli_runs_on_sample_data():
    rows = main(["--sizes", "40", "--overlaps", "0", "--k", "3"])
    assert rows and all(0.0 <= r["recall@3"] <= 1.0 for r in rows)
