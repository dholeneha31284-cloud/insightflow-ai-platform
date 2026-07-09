"""
Project : InsightFlow AI Platform
Module  : Response Validator

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Response Validator.

Purpose
-------
Validates Analytics and RAG responses before
returning them to the user.

Zero Hallucination Policy
-------------------------
If the response cannot be trusted,
return:

"No data available for the requested query."
"""

import logging

logger = logging.getLogger(__name__)


class ResponseValidator:
    """
    Enterprise Response Validator.
    """

    NO_DATA_MESSAGE = (
        "No data available for the requested query."
    )

    INVALID_RESPONSES = {

        "",

        None,

        "None",

        "null",

        "I don't know",

        "Unknown",

        "Not sure",

        "Unable to answer.",

        "Unable to process analytics request.",

        "I could not generate a response.",

        "I could not find relevant information in the indexed documents."

    }

    # ------------------------------------------------------

    def validate(
        self,
        route: str,
        answer: str,
        confidence: float = 0.0,
        source: str | None = None,
        error: str | None = None,
        retrieved_context: list | None = None
    ) -> str:
        """
        Validate final response.
        """

        try:

            # ------------------------------------------
            # Error
            # ------------------------------------------

            if error:

                logger.warning(
                    "Validation failed: %s",
                    error
                )

                return self.NO_DATA_MESSAGE

            # ------------------------------------------
            # Empty
            # ------------------------------------------

            if not answer:

                return self.NO_DATA_MESSAGE

            answer = answer.strip()

            if answer in self.INVALID_RESPONSES:

                return self.NO_DATA_MESSAGE

            # ------------------------------------------
            # Analytics Validation
            # ------------------------------------------

            if route == "analytics":

                if confidence <= 0:

                    return self.NO_DATA_MESSAGE

                if not source:

                    return self.NO_DATA_MESSAGE

                return answer

            # ------------------------------------------
            # Documentation Validation
            # ------------------------------------------

            if route == "documentation":

                if not retrieved_context:

                    return self.NO_DATA_MESSAGE

                if confidence <= 0:

                    return self.NO_DATA_MESSAGE

                return answer

            # ------------------------------------------
            # Unknown Route
            # ------------------------------------------

            return self.NO_DATA_MESSAGE

        except Exception:

            logger.exception(
                "Response validation failed."
            )

            return self.NO_DATA_MESSAGE


# ----------------------------------------------------------
# Singleton
# ----------------------------------------------------------

response_validator = ResponseValidator()