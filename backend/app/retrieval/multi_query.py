
from langchain_core.messages import SystemMessage, HumanMessage

from backend.app.generation.llm_factory import get_llm


class MultiQueryGenerator:

    def __init__(self, num_queries: int = 3):
        self.llm = get_llm()
        self.num_queries = num_queries

    def generate_queries(self, question: str) -> list[str]:

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        messages = [
            SystemMessage(
                content=(
                    f"Generate {self.num_queries} alternative search "
                    "queries for the user's question. Each query must "
                    "preserve the same information need but use different "
                    "wording or terminology. Do not answer. Return only "
                    "one query per line, without numbering."
                )
            ),
            HumanMessage(content=question.strip())
        ]

        response = self.llm.invoke(messages)
        content = response.content

        if not isinstance(content, str):
            raise ValueError("Unexpected LLM response.")

        queries = [question.strip()]

        for line in content.splitlines():
            query = line.strip()
            query = query.lstrip("0123456789.-*) ").strip()
            query = query.strip('"').strip("'")

            if query and query.lower() not in {
                item.lower() for item in queries
            }:
                queries.append(query)

        return queries[:self.num_queries + 1]
