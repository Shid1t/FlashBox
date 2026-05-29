from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://flashbox:flashbox123@localhost:5432/flashbox"
    SECRET_KEY: str = "flashbox-dev-secret-key-2024"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    UPLOAD_DIR: str = "./app/uploads"
    MAX_UPLOAD_SIZE: int = 10485760

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()
