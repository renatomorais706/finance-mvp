# config.py — fallback seguro para pydantic v1/v2
# Tenta usar pydantic v2 pydantic_settings; se não existir, usa pydantic v1.

try:
    # pydantic v2 (opcional)
    from pydantic_settings import BaseSettings  # type: ignore
    from pydantic import Field
    PydanticSettingsMode = 2
except Exception:
    # fallback pydantic v1
    from pydantic import BaseSettings, Field  # type: ignore
    PydanticSettingsMode = 1

from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:postgres@db:5432/postgres"
    JWT_SECRET: str = "changeme"
    GCS_BUCKET: Optional[str] = None
    CELERY_BROKER: Optional[str] = None
    CELERY_BACKEND: Optional[str] = None
    UPLOAD_DIR: Optional[str] = "/app/uploads"
    GOOGLE_APPLICATION_CREDENTIALS: Optional[str] = "/app/vision-credentials.json"

    class Config:
        env_file = ".env"

settings = Settings()
