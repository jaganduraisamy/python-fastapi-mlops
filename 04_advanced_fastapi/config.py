"""Settings come from environment variables, or from the .env file beside this one."""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=Path(__file__).with_name(".env"))

    database_url: str = "postgresql+psycopg://localhost/fastapi_auth"
    secret_key: str = Field(min_length=32)  # no default: the app refuses to start without it
    token_minutes: int = 30


settings = Settings()
