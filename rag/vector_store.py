"""
Project : InsightFlow AI Platform
Module  : Vector Store
"""

from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings

from rag.config import VECTOR_DB_DIR


class VectorStore:

    def __init__(self, embedding_model: Embeddings):

        self.embedding_model = embedding_model

        self.index_path = VECTOR_DB_DIR

    def create(self, documents):

        texts = [

            document["text"]

            for document in documents

        ]

        return FAISS.from_texts(

            texts=texts,

            embedding=self.embedding_model

        )

    def save(self, vector_store):

        vector_store.save_local(

            str(self.index_path)

        )

    def load(self):

        return FAISS.load_local(

            str(self.index_path),

            self.embedding_model,

            allow_dangerous_deserialization=True

        )