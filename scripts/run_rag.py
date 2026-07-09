"""
Project : InsightFlow AI Platform
Module  : Run Enterprise RAG
"""

from rag.knowledge_base import KnowledgeBase
from rag.rag_pipeline import RAGPipeline


print("=" * 60)
print("Initializing Enterprise Knowledge Base")
print("=" * 60)

knowledge_base = KnowledgeBase()

knowledge_base.build()

print("Knowledge Base Ready")

pipeline = RAGPipeline(

    knowledge_base

)

print("\nEnterprise RAG Ready")

while True:

    question = input(

        "\nAsk a Question (exit to quit): "

    ).strip()

    if question.lower() == "exit":

        break

    if not question:

        print(

            "Question cannot be empty."

        )

        continue

    answer = pipeline.ask(

        question

    )

    print("\n" + "=" * 60)

    print("Answer")

    print("=" * 60)

    print(answer)