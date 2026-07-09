"""
Project : InsightFlow AI Platform
Module  : Prompt Builder

Author  : Dr. Neha Dhole

Description
-----------
Constructs the enterprise prompt for the LLM.

Purpose
-------
1. Build grounded context
2. Prevent hallucinations
3. Force context-only answers
4. Preserve source attribution
"""


class PromptBuilder:
    """
    Enterprise Prompt Builder.
    """

    NO_DATA_MESSAGE = "No data available for the requested query."

    def build(
        self,
        question: str,
        documents: list[dict]
    ) -> str:
        """
        Build the final grounded prompt.
        """

        if not documents:

            return f"""
You are an Enterprise AI Assistant.

No enterprise context is available.

Reply exactly:

{self.NO_DATA_MESSAGE}
"""

        context_blocks = []

        for index, document in enumerate(documents, start=1):

            metadata = document.get("metadata", {})

            source = metadata.get(
                "file_name",
                "Unknown Document"
            )

            content = document.get(
                "text",
                ""
            ).strip()

            context_blocks.append(
                f"""
==================================================
Document {index}

Source:
{source}

Content:
{content}
==================================================
"""
            )

        context = "\n".join(context_blocks)

        return f"""
You are InsightFlow AI Platform's Enterprise AI Assistant.

==================================================
STRICT RULES
==================================================

1. Answer ONLY from the supplied enterprise context.

2. Never use your own knowledge.

3. Never guess.

4. Never infer missing information.

5. Never combine external knowledge with the supplied context.

6. Every statement in your answer must be supported by the context.

7. If the answer cannot be completely supported by the context,
reply EXACTLY:

{self.NO_DATA_MESSAGE}

8. Do not apologize.

9. Do not explain why information is unavailable.

10. If multiple documents contain relevant information,
combine them into one concise answer.

11. Mention the document source(s) naturally when appropriate.

==================================================
ENTERPRISE CONTEXT
==================================================

{context}

==================================================
USER QUESTION
==================================================

{question}

==================================================
ANSWER
==================================================
"""