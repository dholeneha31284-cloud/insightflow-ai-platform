"""
Project : InsightFlow AI Platform
Module  : Workflow Test

Author  : Dr. Neha Dhole

Purpose
-------
Enterprise Workflow Validation
"""

import time
import logging

from agents.workflow import EnterpriseWorkflow

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

# ------------------------------------------------------
# Build Workflow ONLY ONCE
# ------------------------------------------------------

workflow = EnterpriseWorkflow().build()


def execute_test(question: str):

    state = {

        "question": question,

        "route": "",

        "intent": "",

        "confidence": 0.0,

        "reason": "",

        "answer": "",

        "retrieved_context": [],

        "structured_data": "",

        "prompt": "",

        "execution_time": 0.0,

        "error": ""

    }

    start = time.perf_counter()

    result = workflow.invoke(state)

    execution_time = round(
        time.perf_counter() - start,
        3
    )

    print("\n" + "=" * 100)
    print(f"QUESTION : {question}")
    print("=" * 100)

    print(f"Route          : {result['route']}")
    print(f"Intent         : {result['intent']}")
    print(f"Confidence     : {result['confidence']:.2f}")
    print(f"Execution Time : {execution_time} sec")

    print("\nAnswer")
    print("-" * 100)
    print(result["answer"])

    if result.get("error"):

        print("\nError")
        print("-" * 100)
        print(result["error"])

    print("=" * 100)


if __name__ == "__main__":

    logger.info("Starting Enterprise Workflow Tests")

    TEST_CASES = [

        # Analytics
        "Show monthly revenue",
        "Show total customers",
        "Show active subscriptions",
        "Show payment summary",
        "Show support analytics",

        # RAG
        "Explain refund policy",
        "Explain subscription guide",
        "What is cancellation policy?",

        # Unsupported
        "Who is Elon Musk?",
        "Capital of France"

    ]

    for question in TEST_CASES:

        execute_test(question)

    logger.info("Workflow Tests Completed")