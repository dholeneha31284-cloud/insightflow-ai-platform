"""
Project : InsightFlow AI Platform
Module  : Text Splitter

Purpose
-------
Splits enterprise documents into chunks
for embedding generation.
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

from rag.exceptions import TextSplitterError


class EnterpriseTextSplitter:
    """
    Enterprise Text Splitter
    """

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=CHUNK_SIZE,

            chunk_overlap=CHUNK_OVERLAP,

            length_function=len

        )

    def split(self, text: str) -> list[str]:
        """
        Split document into chunks.
        """

        try:

            if not text.strip():
                return []

            return self.splitter.split_text(text)

        except Exception as exc:

            raise TextSplitterError(
                "Failed to split document into chunks."
            ) from exc