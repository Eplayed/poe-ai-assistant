from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[4]
DEFAULT_P2_RELEASE_DIR = (
    PROJECT_ROOT.parent / "p2-database" / "translated-data" / "release"
)


class Settings(BaseSettings):
    """Application settings."""

    app_name: str = "poe-ai-assistant"
    api_prefix: str = "/api/v1"
    p2_database_release_dir: Path = Field(default=DEFAULT_P2_RELEASE_DIR)

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
