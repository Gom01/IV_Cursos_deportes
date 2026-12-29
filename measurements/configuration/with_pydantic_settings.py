from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    log_level: str = "INFO"
    server_address: str = ""


settings = Settings()

print(f"LOG_LEVEL: {settings.log_level}")
print(f"SERVER_ADDRESS: {settings.server_address}")