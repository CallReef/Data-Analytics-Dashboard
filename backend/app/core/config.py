from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # Database
    database_url: str = "sqlite:///./data_dashboard.db"
    
    # API Keys
    yahoo_finance_api_key: Optional[str] = None
    alpha_vantage_api_key: Optional[str] = None
    
    # JWT
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS
    allowed_origins: list = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    # Data refresh intervals
    data_refresh_interval_hours: int = 1
    
    class Config:
        env_file = ".env"

settings = Settings()