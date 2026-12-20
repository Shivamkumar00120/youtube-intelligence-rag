
from langchain_core.messages import SystemMessage, HumanMessage

from backend.app.generation.llm_factory import get_llm


class QueryRewriter:

    def __init__(self):
        self.llm = get_llm()

    def rewrite(self, question: str) -> str:
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        messages = [
            SystemMessage(
                content=(
                    "Rewrite the user's question into a clear and "
                    "specific search query for a YouTube transcript. "
                    "Preserve technical terminology and original intent. "
                    "Do not answer the question. Return only the query."
                )
            ),
            HumanMessage(content=question.strip())
        ]

        response = self.llm.invoke(messages)
        result = response.content

        if not isinstance(result, str):
            raise ValueError("Unexpected LLM response.")

        return result.strip().strip('"') or question.strip()
