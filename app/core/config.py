import os
from enum import Enum
from pathlib import Path
from typing import Optional
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class EnvironmentOption(str, Enum):
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"


class BrokerType(str, Enum):
    ZERODHA = "zerodha"
    ANGELONE = "angelone"
    GROWW = "groww"


class Settings(BaseSettings):
    PROJECT_NAME: str = "Multi-Broker FastAPI Platform"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: EnvironmentOption = EnvironmentOption.DEVELOPMENT
    DEBUG: bool = True

    # Logging
    LOGGER_PATH: str = os.getenv("LOGGER_PATH", "logs/app.log")

    # Database
    DATABASE_URL: Optional[str] = None  # Set in .env to override (e.g., sqlite+aiosqlite:///./trading_app.db)
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "shamim"
    DB_NAME: str = "fin_risk"

    # Security & Tokens
    JWT_SECRET_KEY: str = "CHANGE_IN_PRODUCTION_SECRET_KEY"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Active Broker
    DEFAULT_BROKER: BrokerType = BrokerType.ZERODHA

    # Broker Credentials
    KITE_API_KEY: Optional[SecretStr] = Field(default=None, alias="KITE_API_KEY")
    KITE_API_SECRET: Optional[SecretStr] = Field(default=None, alias="KITE_API_SECRET")

    model_config = SettingsConfigDict(
        env_file=os.path.join(BASE_DIR, ".env"),
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

    @property
    def async_database_url(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"


settings = Settings()