from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):

    APP_NAME: str

    DATABASE_URL: str

    LLM_TIMEOUT_SECONDS: int = 30

    GOOGLE_API_KEY: str

    model_config = SettingsConfigDict(
        env_file=".env"
    )


settings = Settings()