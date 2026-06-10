"""
app/core/config.py

Application configuration loaded from environment variables via Pydantic Settings.
All config is accessed through the `settings` singleton — never os.environ directly.
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Application
    app_env: str = "development"
    base_url: str = "http://localhost:8000"

    # Security
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    # Database
    database_url: str

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Rate Limiting
    rate_limit_requests: int = 20
    rate_limit_window_seconds: int = 60

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
