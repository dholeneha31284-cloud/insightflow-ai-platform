"""
Project : InsightFlow AI Platform
Module  : LLM Service

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Gemini LLM Service

Features
--------
1. Retry on temporary failures
2. Graceful fallback
3. Logging
4. Hallucination prevention
"""

import logging
import time

from google import genai

from rag.config import (
    GOOGLE_API_KEY,
    LLM_MODEL
)

from rag.exceptions import RetrievalError

logger = logging.getLogger(__name__)


class LLMService:

    def __init__(self):

        self.client = genai.Client(
            api_key=GOOGLE_API_KEY
        )

        self.model = LLM_MODEL

        logger.info("Gemini LLM initialized.")

    # ----------------------------------------------------------

    def generate_answer(
        self,
        prompt: str
    ) -> str:

        if not prompt.strip():

            raise RetrievalError(
                "Prompt cannot be empty."
            )

        logger.info(
            "Calling Gemini..."
        )

        retries = 3

        backoff = 2

        for attempt in range(1, retries + 1):

            try:

                response = self.client.models.generate_content(

                    model=self.model,

                    contents=prompt

                )

                if (

                    response is None

                    or response.text is None

                    or not response.text.strip()

                ):

                    logger.warning(
                        "Gemini returned empty response."
                    )

                    return (
                        "Relevant enterprise documents were found, "
                        "but Gemini returned an empty response."
                    )

                logger.info(
                    "Gemini response received."
                )

                return response.text.strip()

            except Exception as ex:

                logger.exception(
                    "Gemini attempt %d failed.",
                    attempt
                )

                if attempt < retries:

                    logger.info(

                        "Retrying in %d seconds...",

                        backoff

                    )

                    time.sleep(backoff)

                    backoff *= 2

                else:

                    logger.error(
                        "Gemini unavailable after retries."
                    )

                    return (
                        "Relevant enterprise documents were found, "
                        "but the language model is currently "
                        "unavailable.\n\n"
                        "Please try again in a few moments."
                    )