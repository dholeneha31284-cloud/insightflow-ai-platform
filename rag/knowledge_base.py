"""
Project : InsightFlow AI Platform
Module  : Enterprise Knowledge Base

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Knowledge Base.

Responsibilities
----------------
1. Load enterprise documents
2. Extract metadata
3. Split documents
4. Generate embeddings
5. Build FAISS vector database
6. Load existing vector database
7. Lazy initialization
"""

import logging

from rag.document_loader import DocumentLoader
from rag.embedding_adapter import GeminiEmbeddingAdapter
from rag.metadata_extractor import MetadataExtractor
from rag.text_splitter import EnterpriseTextSplitter
from rag.vector_store import VectorStore

logger = logging.getLogger(__name__)


class KnowledgeBase:
    """
    Enterprise Knowledge Base.
    """

    def __init__(self):

        self.loader = DocumentLoader()

        self.metadata = MetadataExtractor()

        self.splitter = EnterpriseTextSplitter()

        self.embedding = GeminiEmbeddingAdapter()

        self.vector_store = VectorStore(
            self.embedding
        )

        self.documents = []

        self.vector_db = None

        self.initialized = False

        logger.info(
            "Knowledge Base Created."
        )

    # -----------------------------------------------------

    def initialize(self):
        """
        Initialize the Knowledge Base.

        1. Load existing FAISS index if available.
        2. Rebuild in-memory document chunks.
        3. Build embeddings only if index does not exist.
        """

        if self.initialized:
            return

        logger.info(
            "Initializing Knowledge Base..."
        )

        # -----------------------------------------
        # Try loading existing FAISS index
        # -----------------------------------------

        try:

            self.vector_db = self.vector_store.load()

            logger.info(
                "Existing Vector Store Loaded."
            )

            # Rebuild document chunks
            self.documents.clear()

            files = self.loader.get_documents()

            for file in files:

                metadata = self.metadata.extract(file)

                text = self.loader.load_document(file)

                if not text or not text.strip():
                    continue

                chunks = self.splitter.split(text)

                for index, chunk in enumerate(chunks):

                    if not chunk.strip():
                        continue

                    self.documents.append(
                        {
                            "text": chunk,
                            "metadata": {
                                **metadata,
                                "chunk_id": index
                            }
                        }
                    )

            logger.info(
                "Loaded %d document chunks.",
                len(self.documents)
            )

            self.initialized = True

            return

        except Exception:

            logger.info(
                "No existing Vector Store found. Building..."
            )

            self.build()

            self.initialized = True

    # -----------------------------------------------------

    def build(self):
        """
        Build a new Knowledge Base.
        """
        

        logger.info(
            "Building Knowledge Base..."
        )

        self.documents.clear()

        files = self.loader.get_documents()

        if not files:

            logger.warning(
                "No documents found."
            )

            return

        for file in files:

            metadata = self.metadata.extract(
                file
            )

            text = self.loader.load_document(
                file
            )

            if not text or not text.strip():

                continue

            chunks = self.splitter.split(
                text
            )

            for index, chunk in enumerate(chunks):

                if not chunk.strip():

                    continue

                self.documents.append(

                    {

                        "text": chunk,

                        "metadata": {

                            **metadata,

                            "chunk_id": index

                        }

                    }

                )

        if not self.documents:

            logger.warning(
                "No valid document chunks."
            )

            return

        logger.info(
            "Generating embeddings..."
        )

        self.vector_db = self.vector_store.create(
            self.documents
        )

        self.vector_store.save(
            self.vector_db
        )

        logger.info(
            "Knowledge Base built successfully with %d chunks.",
            len(self.documents)
        )
        
    # -----------------------------------------------------

    def get_vector_store(self):
        """
        Return the enterprise FAISS vector store.
        """

        self.initialize()

        if self.vector_db is None:

            logger.warning(
                "Vector Store is unavailable."
            )

        return self.vector_db

    # -----------------------------------------------------

    def get_documents(self):
        """
        Return indexed enterprise document chunks.
        """

        self.initialize()

        return self.documents