from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    DATABASE_URL: str = Field(default="postgresql+asyncpg://postgres:postgres@localhost:5432/omnitick")
    REDIS_URL: str = Field(default="redis://localhost:6379/0")
    SECRET_KEY: str = Field(default="changeme-secret-key-in-production")
    MAIL_API_KEY: str = Field(default="")
    ENVIRONMENT: str = Field(default="development")
    LOG_LEVEL: str = Field(default="INFO")
    API_VERSION: str = Field(default="v1")

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
