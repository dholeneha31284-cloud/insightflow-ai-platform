"""
Project : InsightFlow AI Platform
Module  : Workflow Test

Purpose
-------
Tests the complete LangGraph workflow.
"""

from agents.workflow import EnterpriseWorkflow


workflow = EnterpriseWorkflow().build()


while True:

    question = input("\nAsk Question (exit to quit): ").strip()

    if question.lower() == "exit":
        break

    result = workflow.invoke(

        {
            "question": question,
            "route": "",
            "intent": "",
            "confidence": 0.0,
            "reason": "",
            "retrieved_context": [],
            "structured_data": "",
            "prompt": "",
            "answer": "",
            "execution_time": 0.0,
            "error": ""
        }

    )

    print("\n" + "=" * 60)

    print("Workflow Result")

    print("=" * 60)

    print(f"Route       : {result['route']}")

    print(f"Intent      : {result['intent']}")

    print(f"Confidence  : {result['confidence']}")

    print(f"Reason      : {result['reason']}")

    print("\nAnswer\n")

    print(result["answer"])