from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    app_env: str = "local"
    llm_api_key: str = "ollama"
    llm_base_url: str = "http://localhost:11434/v1"
    llm_model: str = "qwen2.5:7b"
    embedding_model: str = "bge-m3:latest"
    chroma_host: str = "localhost"
    chroma_port: int = 8000
    chroma_collection: str = "engineering_docs"
    chroma_tenant: str = "default_tenant"
    chroma_database: str = "default_database"
    postgres_dsn: str = "postgresql://postgres:postgres@localhost:5432/debugger"
    retrieval_top_k: int = 5


settings = Settings()
