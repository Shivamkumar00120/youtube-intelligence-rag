from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):

    app_env: str = "development"
    # LLM provider
    llm_provider: str = "openrouter"
    openrouter_api_key: str = ""
    openrouter_model: str = "openrouter/free"

    # Embeddings
    embedding_model: str = (
        "sentence-transformers/all-MiniLM-L6-v2"
    )
    # Vector database
    vector_store: str = "faiss"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
    # Transcript provider
    transcript_provider: str = "supadata"
    supadata_api_key: str = ""
settings = Settings()
