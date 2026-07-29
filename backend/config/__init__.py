import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    MONGODB_DATABASE_URL: str
    MONGODB_DATABASE_NAME: str
    CORS_ORIGINS: str = "*"

    model_config = SettingsConfigDict(
        env_file=".env" if os.path.exists(".env") else None
    )


config = Settings()
