"""
Project : InsightFlow AI Platform
Module  : Embedding Service
"""

from google import genai

from rag.config import (
    GOOGLE_API_KEY,
    EMBEDDING_MODEL
)


class EmbeddingService:
    """
    Enterprise Embedding Service
    """

    def __init__(self):

        self.client = genai.Client(
            api_key=GOOGLE_API_KEY
        )

    def generate_embedding(self, text: str):

        response = self.client.models.embed_content(

            model=EMBEDDING_MODEL,

            contents=text

        )

        return response.embeddings[0].values