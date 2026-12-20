
from langchain_openai import ChatOpenAI

from backend.app.core.config import settings


def get_llm():

    if settings.llm_provider == "openrouter":

        if not settings.openrouter_api_key:
            raise ValueError(
                "OPENROUTER_API_KEY is missing in .env"
            )

        return ChatOpenAI(
            model=settings.openrouter_model,
            api_key=settings.openrouter_api_key,
            base_url="https://openrouter.ai/api/v1",
            temperature=0.2,
            max_retries=2,
        )

    raise ValueError(
        f"Unsupported LLM provider: {settings.llm_provider}"
    )
