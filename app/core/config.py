from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    SECRET_KEY: str
    REDIS_HOST: str
    REDIS_PORT: int
    REDIS_DB: int
    DATABASE_URL: str
    PRICE_PER_1K: float

    model_config = SettingsConfigDict(
        env_file=str(APP_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )


# Settings will be loaded from the .env file specified in model_config
settings = Settings() # type: ignore[call-arg]
