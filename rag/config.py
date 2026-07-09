"""
Project : InsightFlow AI Platform
Module  : Configuration

Purpose
-------
Centralized application configuration shared across
all Enterprise RAG components.
"""

from pathlib import Path
import os

from dotenv import load_dotenv

from rag.exceptions import ConfigurationError

# =============================================================================
# Load Environment Variables
# =============================================================================

load_dotenv()

# =============================================================================
# Project Paths
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

DOCUMENT_DIR = DATA_DIR / "documents"

PROCESSED_DOCUMENT_DIR = DATA_DIR / "processed_documents"

VECTOR_DB_DIR = PROJECT_ROOT / "vector_db"

LOG_DIR = PROJECT_ROOT / "logs"

# =============================================================================
# Automatically Create Required Directories
# =============================================================================

DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)

PROCESSED_DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)

VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# Supported Document Types
# =============================================================================

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".md",
}

# =============================================================================
# Text Chunking Configuration
# =============================================================================

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

# =============================================================================
# Retrieval Configuration
# =============================================================================

TOP_K = 5

SIMILARITY_THRESHOLD = 0.75

# =============================================================================
# AI Models
# =============================================================================

LLM_MODEL = "gemini-2.5-flash"

EMBEDDING_MODEL = "models/gemini-embedding-2"

# =============================================================================
# Environment Variables
# =============================================================================

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ConfigurationError(
        "GOOGLE_API_KEY not found. Configure it inside the .env file."
    )