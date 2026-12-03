from collections import Counter, defaultdict
from heapq import nsmallest
from math import isfinite, log1p

from .tokenizer import BaseTokenizer


class InvertedIndex:
    """Index token counts by term. Document IDs follow insertion order."""

    def __init__(self, tokenizer: BaseTokenizer):
        self.tokenizer = tokenizer
        self.postings: dict[str, list[tuple[int, int]]] = defaultdict(list)
        self.lengths: list[int] = []
        self.total_length = 0

    def add_document(self, text: str) -> int:
        tokens = self.tokenizer.tokenize(text)
        doc_id = len(self.lengths)
        for term, frequency in Counter(tokens).items():
            self.postings[term].append((doc_id, frequency))
        self.lengths.append(len(tokens))
        self.total_length += len(tokens)
        return doc_id


class BM25:
    def __init__(self, index: InvertedIndex, k1: float = 1.2, b: float = 0.75):
        if not isfinite(k1) or k1 < 0 or not 0 <= b <= 1:
            raise ValueError("k1 must be finite and nonnegative, and b must be in [0, 1]")
        self.index = index
        self.k1 = k1
        self.b = b

    def search(self, query: str, top_k: int = 5) -> list[tuple[int, float]]:
        """Return matching (document ID, score) pairs, breaking ties by insertion order."""
        index = self.index
        if top_k <= 0 or not index.total_length:
            return []

        count = len(index.lengths)
        avg_length = index.total_length / count
        # Scale the BM25 denominator by (k1 + 1) to keep large finite k1 values stable.
        scaled_k1 = self.k1 / (self.k1 + 1)
        scores: dict[int, float] = defaultdict(float)
        for term, query_frequency in Counter(index.tokenizer.tokenize(query)).items():
            postings = index.postings.get(term)
            if not postings:
                continue
            df = len(postings)
            idf = log1p((count - df + 0.5) / (df + 0.5))
            for doc_id, tf in postings:
                norm = 1 - self.b + self.b * (index.lengths[doc_id] / avg_length)
                saturation = tf / (tf / (self.k1 + 1) + scaled_k1 * norm)
                scores[doc_id] += query_frequency * idf * saturation

        return nsmallest(top_k, scores.items(), key=lambda hit: (-hit[1], hit[0]))
