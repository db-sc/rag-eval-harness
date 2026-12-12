"""Split documents into overlapping word windows."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    doc_id: str
    index: int
    text: str


def chunk_words(doc_id: str, text: str, size: int = 120, overlap: int = 30) -> list[Chunk]:
    if size <= 0:
        raise ValueError("size must be positive")
    if not 0 <= overlap < size:
        raise ValueError("overlap must be >= 0 and smaller than size")
    words = text.split()
    step = size - overlap
    chunks = []
    for i, start in enumerate(range(0, max(len(words) - overlap, 1), step)):
        piece = words[start:start + size]
        if piece:
            chunks.append(Chunk(doc_id, i, " ".join(piece)))
    return chunks
