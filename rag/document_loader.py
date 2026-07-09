"""
Project : InsightFlow AI Platform
Module  : Document Loader

Purpose
-------
Loads enterprise documents from the document directory.

Supported Formats
-----------------
PDF
DOCX
TXT
Markdown
"""

from pathlib import Path

from pypdf import PdfReader
from docx import Document

from rag.config import (
    DOCUMENT_DIR,
    SUPPORTED_EXTENSIONS
)


class DocumentLoader:

    def __init__(self):

        self.document_directory = DOCUMENT_DIR

    def get_documents(self):

        return [

            file

            for file in self.document_directory.iterdir()

            if file.is_file()

            and file.suffix.lower() in SUPPORTED_EXTENSIONS

        ]

    def load_document(
        self,
        file_path: Path
    ) -> str:

        extension = file_path.suffix.lower()

        if extension == ".pdf":

            return self._read_pdf(file_path)

        elif extension == ".docx":

            return self._read_docx(file_path)

        elif extension in [".txt", ".md"]:

            return file_path.read_text(

                encoding="utf-8"

            )

        raise ValueError(

            f"Unsupported file type: {extension}"

        )

    def _read_pdf(
        self,
        file_path: Path
    ) -> str:

        pdf = PdfReader(file_path)

        text = ""

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:

                text += extracted + "\n"

        return text

    def _read_docx(
        self,
        file_path: Path
    ) -> str:

        document = Document(file_path)

        return "\n".join(

            paragraph.text

            for paragraph in document.paragraphs

            if paragraph.text.strip()

        )