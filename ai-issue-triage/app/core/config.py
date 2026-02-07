from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str
    env: str
    log_level: str
    database_url: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
