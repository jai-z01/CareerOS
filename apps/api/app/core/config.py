from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "CareerOS API"
    database_url: str = (
        "postgresql+psycopg://careeros:change-me@127.0.0.1:5432/careeros"
    )
    document_storage_path: Path = Path("storage/documents")
    max_upload_bytes: int = 10 * 1024 * 1024
    cors_origins: list[str] = [
        "http://127.0.0.1:3000",
        "http://localhost:3000",
    ]


settings = Settings()
