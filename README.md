# rag-eval-harness

A tiny harness for one question that decides most RAG projects: **is retrieval finding the right passage?**

It chunks a folder of documents, indexes them with two simple retrievers (BM25 and TF-IDF), asks a set of questions with known answers, and prints **recall@k** and **MRR** for every combination of chunk size, overlap and retriever.

No API keys, no vector database, no dependencies. It runs in well under a second, which makes it a good place to build intuition before you bring in embeddings and an LLM.

> Demo and learning project. The retrievers are deliberately small and readable, not production search.

## Run it

```bash
python -m rag_eval                                   # default grid, k=3
python -m rag_eval --sizes 30 60 120 --overlaps 0 15 30 --k 1
python -m rag_eval --docs path/to/docs --questions path/to/questions.jsonl
```

Sample output on the bundled data (6 short docs, 12 questions):

```
retriever  size overlap chunks  recall@3    mrr
bm25         80      20     13      1.00   0.86
tfidf        80      20     13      0.92   0.83
bm25         80       0     12      0.83   0.75
...
bm25         20       0     40      0.58   0.46
```

Small chunks with no overlap cut answers in half. Overlap buys most of the gain back.

## How a hit is counted

Each line in `questions.jsonl` has the question, the source `doc`, and an `evidence` phrase:

```json
{"question": "Why are reads slow after deleting lots of rows?", "doc": "cassandra", "evidence": "tombstones slow reads"}
```

A retrieved chunk counts as a hit only if it comes from that document **and** contains the evidence phrase. That way chunking choices show up in the score, not just "did we find the right file".

## Layout

```
rag_eval/chunking.py    word windows with overlap
rag_eval/retrieval.py   BM25 and TF-IDF cosine, pure Python
rag_eval/metrics.py     recall@k and reciprocal rank
rag_eval/__main__.py    grid runner and table
data/                   sample docs and questions
tests/                  pytest
```

## Ideas to extend

- Swap in an embedding retriever and compare it with BM25 on the same questions.
- Add hybrid search (BM25 + vectors) and a re-ranker.
- Point it at your own docs and write 20 real questions. That set will tell you more than any benchmark.

## Licence

MIT
