"""
Project : InsightFlow AI Platform
Module  : Metadata Extractor

Purpose
-------
Extracts metadata for enterprise documents.

Output
------
Dictionary containing document metadata.
"""

from pathlib import Path
from datetime import datetime


class MetadataExtractor:

    """
    Extract metadata from enterprise documents.
    """

    @staticmethod
    def extract(file_path: Path):

        stats = file_path.stat()

        return {

            "file_name": file_path.name,

            "file_extension": file_path.suffix.lower(),

            "file_size_bytes": stats.st_size,

            "created_time": datetime.fromtimestamp(
                stats.st_ctime
            ),

            "modified_time": datetime.fromtimestamp(
                stats.st_mtime
            ),

            "document_path": str(file_path)

        }