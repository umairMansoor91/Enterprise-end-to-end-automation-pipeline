from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Enterprise AI Automation Platform"
    env: str = "development"
    database_url: str = "postgresql+asyncpg://postgres:postgres@postgres:5432/automation"
    redis_url: str = "redis://redis:6379/0"
    jwt_secret: str = "change-me"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
