
from pydantic_settings import BaseSettings



class EnvVariables(BaseSettings):
    OPENAI_API_KEY: str
    ANTHROPIC_API_KEY: str
    ANTHROPIC_MODEL: str

class Settings(EnvVariables):
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


