from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All settings come from environment variables prefixed RELAYCHAT_ (see .env.example)."""

    model_config = SettingsConfigDict(env_prefix="RELAYCHAT_", env_file=".env", extra="ignore")

    env: str = "development"
    database_url: str = "postgresql+psycopg://relaychat:relaychat@localhost:5432/relaychat"
    redis_url: str = "redis://localhost:6379/0"
    jwt_secret: str = "dev-only-secret-change-me"
    jwt_algorithm: str = "HS256"
    jwt_ttl_minutes: int = 30


@lru_cache
def get_settings() -> Settings:
    return Settings()
