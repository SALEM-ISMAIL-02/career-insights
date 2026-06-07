from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b-gpu"
    ollama_timeout_seconds: int = 180
    app_title: str = "Career Insights API"
    app_version: str = "1.0.0"


settings = Settings()
