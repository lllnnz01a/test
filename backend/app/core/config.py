from __future__ import annotations

from functools import lru_cache
from typing import Any, List

from pydantic import AnyUrl, BaseSettings, Field, validator


class Settings(BaseSettings):
    project_name: str = "Wealth Hub"
    api_v1_prefix: str = "/api/v1"
    secret_key: str = Field("dev-secret", env="SECRET_KEY")
    access_token_expire_minutes: int = 60 * 24
    algorithm: str = "HS256"

    postgres_user: str = Field("postgres", env="POSTGRES_USER")
    postgres_password: str = Field("postgres", env="POSTGRES_PASSWORD")
    postgres_db: str = Field("wealth", env="POSTGRES_DB")
    postgres_server: str = Field("db", env="POSTGRES_SERVER")
    postgres_port: str = Field("5432", env="POSTGRES_PORT")

    celery_broker_url: AnyUrl = Field("redis://redis:6379/0", env="CELERY_BROKER_URL")
    celery_result_backend: AnyUrl = Field(
        "redis://redis:6379/1", env="CELERY_RESULT_BACKEND"
    )

    cors_origins: List[str] = Field(default_factory=lambda: ["http://localhost:3000"])

    class Config:
        env_file = ".env"
        case_sensitive = True

    @validator("cors_origins", pre=True)
    def assemble_cors_origins(cls, v: Any) -> List[str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",") if i]
        if isinstance(v, str):
            return [i.strip().strip('"') for i in v.strip("[]").split(",") if i]
        if isinstance(v, list):
            return v
        raise ValueError(v)

    @property
    def sqlalchemy_database_uri(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_server}:{self.postgres_port}/{self.postgres_db}"
        )


@lru_cache()
def get_settings() -> Settings:
    return Settings()
