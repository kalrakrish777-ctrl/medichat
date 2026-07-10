from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    openai_api_key: str
    openai_model: str = "gpt-4o-mini"
    database_url: str = "sqlite+aiosqlite:///./medichat.db"
    max_history_length: int = 50

    class Config:
        env_file = ".env"


settings = Settings()
