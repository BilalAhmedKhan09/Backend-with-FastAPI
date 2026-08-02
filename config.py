from pathlib import Path
from pydantic_settings import SettingsConfigDict,BaseSettings

class Settings(BaseSettings):
    POSTGRES_PASSWORD:str 
    POSTGRES_USER:str
    POSTGRES_DB:str
    POSTGRES_PORT:int
    POSTGRES_SERVER:str 
    model_config = SettingsConfigDict(
        env_file = ".env",
        extra = "ignore"
    )

    @property
    def POSTGRES_URL(self):
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

settings = Settings()
