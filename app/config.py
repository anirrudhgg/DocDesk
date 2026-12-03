from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings, read from environment variables or the .env file."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "DocDesk"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://docdesk:docdesk@localhost:5432/docdesk"
    redis_url: str = "redis://localhost:6379/0"
    ollama_base_url: str = "http://localhost:11434"
    jwt_secret: str = "change-me"


@lru_cache
def get_settings() -> Settings:
    """Create the settings once and reuse them."""
    return Settings()
