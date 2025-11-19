from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    REDIS_URL: str = "redis://localhost:6379/0"
    DEFAULT_MODELS: dict = {
        "chat": "llama3:8b",
        "summarize": "mistral:7b",
        "code": "codellama:7b",
        "default": "llama3:8b"
    }
    CACHE_TTL_SECONDS: int = 60 * 60  # 1 hour
    RATE_LIMIT_PER_MIN: int = 120

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
