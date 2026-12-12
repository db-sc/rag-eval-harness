"""Run a grid of chunking x retriever settings and print a comparison table.

    python -m rag_eval                      # default grid on the sample data
    python -m rag_eval --sizes 60 120 --overlaps 0 20 --k 3
"""

import argparse
import json
from pathlib import Path

from .chunking import chunk_words
from .metrics import recall_at_k, reciprocal_rank
from .retrieval import RETRIEVERS

ROOT = Path(__file__).resolve().parent.parent


def load(docs_dir: Path, questions_file: Path):
    docs = {p.stem: p.read_text(encoding="utf-8") for p in sorted(docs_dir.glob("*.md"))}
    questions = [json.loads(line) for line in questions_file.read_text(encoding="utf-8").splitlines() if line.strip()]
    return docs, questions


def evaluate(docs, questions, size, overlap, retriever, k):
    chunks = [c for doc_id, text in docs.items() for c in chunk_words(doc_id, text, size, overlap)]
    index = RETRIEVERS[retriever](chunks)
    recall = mrr = 0.0
    for q in questions:
        # A hit is a chunk from the right document that also contains the evidence,
        # so chunk size and overlap matter, not just the document.
        ev = q.get("evidence", "").lower()
        ids = [c.doc_id if ev in c.text.lower() else "-" for c in index.search(q["question"], k)]
        recall += recall_at_k(ids, q["doc"], k)
        mrr += reciprocal_rank(ids, q["doc"])
    n = len(questions)
    return {"size": size, "overlap": overlap, "retriever": retriever, "chunks": len(chunks),
            f"recall@{k}": recall / n, "mrr": mrr / n}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--docs", type=Path, default=ROOT / "data" / "docs")
    ap.add_argument("--questions", type=Path, default=ROOT / "data" / "questions.jsonl")
    ap.add_argument("--sizes", type=int, nargs="+", default=[20, 40, 80])
    ap.add_argument("--overlaps", type=int, nargs="+", default=[0, 20])
    ap.add_argument("--retrievers", nargs="+", default=list(RETRIEVERS), choices=list(RETRIEVERS))
    ap.add_argument("--k", type=int, default=3)
    args = ap.parse_args(argv)

    docs, questions = load(args.docs, args.questions)
    rows = [evaluate(docs, questions, s, o, r, args.k)
            for s in args.sizes for o in args.overlaps if o < s for r in args.retrievers]
    rows.sort(key=lambda r: (r[f"recall@{args.k}"], r["mrr"]), reverse=True)

    print(f"{len(docs)} docs, {len(questions)} questions, k={args.k}\n")
    print(f"{'retriever':<9} {'size':>5} {'overlap':>7} {'chunks':>6} {'recall@' + str(args.k):>9} {'mrr':>6}")
    for r in rows:
        print(f"{r['retriever']:<9} {r['size']:>5} {r['overlap']:>7} {r['chunks']:>6} {r[f'recall@{args.k}']:>9.2f} {r['mrr']:>6.2f}")
    return rows


if __name__ == "__main__":
    main()
