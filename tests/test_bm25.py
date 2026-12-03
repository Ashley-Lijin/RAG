import math
import unittest

from src.bm25 import BM25, InvertedIndex
from src.tokenizer import Tokenizer


class BM25Tests(unittest.TestCase):
    def setUp(self):
        self.index = InvertedIndex(Tokenizer(stopword=["the"]))
        self.ranker = BM25(self.index, k1=1, b=1)

    def test_scores_with_repeated_terms_and_length_normalization(self):
        for text in ["red red fox", "red", "blue blue"]:
            self.index.add_document(text)

        hits = self.ranker.search("RED red fox")
        self.assertEqual([doc_id for doc_id, _ in hits], [0, 1])
        # Average length is 2. Red occurs in two documents and fox in one.
        self.assertAlmostEqual(hits[0][1], 2 * math.log(1.6) * 4 / 3.5 + math.log(8 / 3) * 2 / 2.5)
        self.assertAlmostEqual(hits[1][1], 2 * math.log(1.6) * 2 / 1.5)

    def test_large_finite_k1(self):
        self.index.add_document("fox fox")
        hits = BM25(self.index, k1=1e308).search("fox")
        self.assertAlmostEqual(hits[0][1], 2 * math.log(4 / 3))

    def test_empty_documents_ties_and_limits(self):
        self.assertEqual(self.ranker.search("fox"), [])
        self.index.add_document("the")
        self.assertEqual(self.ranker.search("fox"), [])
        for text in ["fox", "fox", "fox"]:
            self.index.add_document(text)
        hits = self.ranker.search("The FOX!", top_k=2)
        self.assertEqual([doc_id for doc_id, _ in hits], [1, 2])
        self.assertAlmostEqual(hits[0][1], math.log(10 / 7) * 2 / (1 + 4 / 3))
        self.assertEqual(hits[0][1], hits[1][1])
        for query in ["", "the", "unknown"]:
            self.assertEqual(self.ranker.search(query), [])
        self.assertEqual(self.ranker.search("fox", top_k=0), [])
