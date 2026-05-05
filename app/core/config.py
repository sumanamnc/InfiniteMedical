from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./test.db"

    app_name: str = "Patient Management System"
    debug: bool = True
    secret_key: str = "02ea6ae85ec3932ed124311aafa57c45e552fe8d2cdb7a84af534239b5ec7d18"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    host: str = "127.0.0.1"
    port: int = 8000

    model_config = ConfigDict(env_file=".env")


settings = Settings()