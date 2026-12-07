from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AI Film Studio"
    app_env: str = "development"
    database_url: str = "sqlite:///./data/ai_film_studio.db"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
