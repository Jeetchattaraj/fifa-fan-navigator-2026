from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from functools import lru_cache

class Settings(BaseSettings):
    """
    Application settings manager utilizing Pydantic BaseSettings 
    for environment variable validation and loading.
    """
    gemini_api_key: str = Field(
        ..., 
        description="The secret authentication token required to access the Google Gemini API framework."
    )
    app_name: str = Field(
        default="FIFA 2026 Smart Fan Navigator", 
        description="The primary internal microservice identifier and title name."
    )
    
    # Secure setup targeting the root environment file definitions
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

@lru_cache
def get_settings() -> Settings:
    """
    Retrieves and caches application configurations using LRU caching 
    to maximize performance and minimize redundant disk I/O reads.
    
    Returns:
        Settings: Instantiated and validated configuration object.
    """
    return Settings()

