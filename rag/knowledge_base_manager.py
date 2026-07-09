"""
Project : InsightFlow AI Platform
Module  : Knowledge Base Manager

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Singleton Knowledge Base Manager.

Features
--------
1. Singleton Pattern
2. Lazy Initialization
3. Thread-safe style implementation
4. Prevent repeated KB creation
"""

import logging

from rag.knowledge_base import KnowledgeBase

logger = logging.getLogger(__name__)


class KnowledgeBaseManager:
    """
    Enterprise Knowledge Base Manager.

    Creates only one KnowledgeBase instance
    during the application lifetime.
    """

    _instance = None

    @classmethod
    def get_instance(cls) -> KnowledgeBase:

        if cls._instance is None:

            logger.info(
                "Creating Enterprise Knowledge Base..."
            )

            cls._instance = KnowledgeBase()

        return cls._instance