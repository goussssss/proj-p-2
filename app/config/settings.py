"""Settings for the app, read from environment variables"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """If a variable isn't set, the default value below is used"""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "patient-monitoring-assistant"
    app_version: str = "0.1.0"
    environment: str = "local"
    log_level: str = "INFO"

    # PostgreSQL connection. The real values go in the .env file
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "philips_fleet_db"
    db_user: str = "postgres"
    db_password: str = ""


@lru_cache
def get_settings() -> Settings:
    """Build the settings once and reuse them"""
    return Settings()