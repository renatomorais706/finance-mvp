from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    DATABASE_URL: str = Field(..., env="DATABASE_URL")
    JWT_SECRET: str = Field(..., env="JWT_SECRET")

    class Config:
        env_file = ".env"
        extra = "ignore"  # <<< PERMITE VARIÁVEIS EXTRAS


settings = Settings()
