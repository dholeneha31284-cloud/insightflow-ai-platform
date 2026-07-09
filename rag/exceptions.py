"""
Project : InsightFlow AI Platform
Module  : Custom Exceptions

Purpose
-------
Defines application-specific exceptions used
throughout the Enterprise Knowledge Retrieval Platform.
"""


class ConfigurationError(Exception):
    """
    Raised when application configuration is invalid.
    """
    pass


class DocumentLoadError(Exception):
    """
    Raised when a document cannot be loaded.
    """
    pass


class MetadataExtractionError(Exception):
    """
    Raised when metadata extraction fails.
    """
    pass


class TextSplitterError(Exception):
    """
    Raised when text chunking fails.
    """
    pass


class EmbeddingError(Exception):
    """
    Raised when embedding generation fails.
    """
    pass


class VectorStoreError(Exception):
    """
    Raised when FAISS operations fail.
    """
    pass


class RetrievalError(Exception):
    """
    Raised when document retrieval fails.
    """
    pass


class PromptBuilderError(Exception):
    """
    Raised when prompt generation fails.
    """
    pass