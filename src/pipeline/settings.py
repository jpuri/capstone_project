from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    model: str = "gpt-4o-mini"


settings = Settings()
