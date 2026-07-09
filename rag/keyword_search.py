"""
Project : InsightFlow AI Platform
Module  : Keyword Search

Purpose
-------
Performs keyword-based retrieval using BM25.
"""

from rank_bm25 import BM25Okapi

from rag.config import TOP_K
from rag.exceptions import RetrievalError


class KeywordSearch:
    """
    Enterprise BM25 Keyword Search
    """

    def __init__(self, documents: list[dict]):

        self.documents = documents

        self.corpus = [

            document["text"]

            for document in documents

        ]

        if not self.corpus:

            raise RetrievalError(
                "Knowledge Base is empty. Build the index before searching."
            )

        self.tokenized_corpus = [

            text.lower().split()

            for text in self.corpus

        ]

        self.bm25 = BM25Okapi(

            self.tokenized_corpus

        )

    def search(self, query: str):

        if not query.strip():

            raise RetrievalError(
                "Search query cannot be empty."
            )

        tokens = query.lower().split()

        scores = self.bm25.get_scores(

            tokens

        )

        ranked = sorted(

            zip(self.documents, scores),

            key=lambda item: item[1],

            reverse=True

        )

        return [

            item[0]

            for item in ranked[:TOP_K]

        ]