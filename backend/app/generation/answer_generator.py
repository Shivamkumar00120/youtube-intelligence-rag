
from langchain_core.messages import SystemMessage, HumanMessage

from backend.app.generation.llm_factory import get_llm
from backend.app.generation.prompt_templates import (
    SYSTEM_PROMPT,
    build_user_prompt,
)


class AnswerGenerator:

    def __init__(self):
        self.llm = get_llm()

    def generate(self, question: str, context: str) -> str:

        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(
                content=build_user_prompt(question, context)
            ),
        ]

        response = self.llm.invoke(messages)

        return response.content.strip()
