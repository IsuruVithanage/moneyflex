from pydantic import BaseSettings

class Settings(BaseSettings):
    mongodb_uri: str
    database_name: str

    class Config:
        env_file = ".env"

settings = Settings()
