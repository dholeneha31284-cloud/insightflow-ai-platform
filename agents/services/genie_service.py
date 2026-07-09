"""
Project : InsightFlow AI Platform
Module  : Genie Service

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Databricks Genie Service.

Responsibilities
----------------
1. Connect to Databricks Genie
2. Execute analytics query
3. Validate response
4. Handle failures
5. Return standardized response
"""

import logging
import os
from typing import Any, Dict

import requests
from dotenv import load_dotenv
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

load_dotenv()

logger = logging.getLogger(__name__)


class GenieService:
    """
    Enterprise Databricks Genie Service.
    """

    NO_DATA_MESSAGE = "No data available for the requested query."

    def __init__(self):

        self.host = os.getenv("DATABRICKS_HOST", "").rstrip("/")
        self.token = os.getenv("DATABRICKS_TOKEN", "")
        self.space_id = os.getenv("GENIE_SPACE_ID", "")

        if not self.host:
            raise ValueError("DATABRICKS_HOST is not configured.")

        if not self.token:
            raise ValueError("DATABRICKS_TOKEN is not configured.")

        if not self.space_id:
            raise ValueError("GENIE_SPACE_ID is not configured.")

        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

        self.session = requests.Session()

        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[
                429,
                500,
                502,
                503,
                504,
            ],
            allowed_methods=["POST"],
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)

        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

        logger.info("Genie Service Initialized.")

    # ------------------------------------------------------

    def ask(
        self,
        question: str
    ) -> Dict[str, Any]:

        if not question or not question.strip():

            return {
                "success": False,
                "answer": self.NO_DATA_MESSAGE,
                "source": "Databricks Gold Layer",
                "error": "Empty question",
            }

        url = (
            f"{self.host}"
            f"/api/2.0/genie/spaces/{self.space_id}/query"
        )

        payload = {
            "question": question
        }

        try:

            logger.info("Sending request to Databricks Genie.")

            response = self.session.post(
                url=url,
                headers=self.headers,
                json=payload,
                timeout=30,
            )

            response.raise_for_status()

            result = response.json()

            # ----------------------------------------------
            # Validate Response
            # ----------------------------------------------

            answer = (
                result.get("answer")
                or result.get("response")
                or ""
            )

            if not answer.strip():

                logger.warning(
                    "Genie returned no answer."
                )

                return {
                    "success": False,
                    "answer": self.NO_DATA_MESSAGE,
                    "source": "Databricks Gold Layer",
                    "error": "No matching analytics data",
                }

            return {
                "success": True,
                "answer": answer,
                "source": "Databricks Gold Layer",
                "raw": result,
            }

        except requests.Timeout:

            logger.exception("Genie request timed out.")

            return {
                "success": False,
                "answer": self.NO_DATA_MESSAGE,
                "source": "Databricks Gold Layer",
                "error": "Request timeout",
            }

        except requests.RequestException as ex:

            logger.exception("Genie request failed.")

            return {
                "success": False,
                "answer": self.NO_DATA_MESSAGE,
                "source": "Databricks Gold Layer",
                "error": str(ex),
            }

        except Exception as ex:

            logger.exception("Unexpected Genie error.")

            return {
                "success": False,
                "answer": self.NO_DATA_MESSAGE,
                "source": "Databricks Gold Layer",
                "error": str(ex),
            }