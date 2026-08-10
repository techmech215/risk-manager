from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    KITE_API_KEY: str
    KITE_API_SECRET: str
    PROJECT_NAME: str = "KiteConnect Trading API"

    class Config:
        env_file = ".env"

settings = Settings()