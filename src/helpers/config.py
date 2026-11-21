from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME : str
    APP_VERSION : str
    OPENAI_API_KEY : str
    FILE_ALLOWED_TYPES:list
    FILE_MAX_SIZE:int
    FILE_DEFAULT_CHUNK_SIZE:int
    class Config:
        env_file=".env" # any attribute in .env will converted to class as a varible

def get_settings(): # function used to return object from settings
    return Settings()