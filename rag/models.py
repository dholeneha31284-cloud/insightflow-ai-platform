"""
Project : InsightFlow AI Platform
Module  : Domain Models

Purpose
-------
Defines common data models shared across
the Enterprise Knowledge Retrieval Platform.
"""

from dataclasses import dataclass, field


@dataclass
class DocumentMetadata:
    """
    Metadata describing a source document.
    """

    file_name: str
    file_extension: str
    file_size_bytes: int
    created_time: object
    modified_time: object
    document_path: str


@dataclass
class RetrievedDocument:
    """
    Represents one retrieved document chunk.
    """

    text: str

    metadata: DocumentMetadata

    semantic_score: float | None = None

    keyword_score: float | None = None

    final_score: float | None = None


@dataclass
class SearchResponse:
    """
    Final output returned by
    Semantic / Keyword / Hybrid Search.
    """

    documents: list[RetrievedDocument] = field(default_factory=list)