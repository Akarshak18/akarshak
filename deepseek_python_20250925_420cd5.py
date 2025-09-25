import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # Project Info
    PROJECT_NAME = "ShankarAI"
    VERSION = "1.0.0"
    DESCRIPTION = "Advanced AI Chatbot Platform by Akarshak18"
    
    # API Configuration
    API_V1_STR = "/api/v1"
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    
    # Database
    DATABASE_URL = os.getenv(
        "DATABASE_URL", 
        "postgresql://admin:Ekaa@021123@postgres:5432/shankarai"
    )
    
    # Redis
    REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379")
    
    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "shankarai_secret_2024_Ekaa@021123")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    
    # API Rate Limiting
    RATE_LIMIT_PER_MINUTE = 60
    
    # GitHub Info
    GITHUB_USERNAME = "Akarshak18"
    GITHUB_REPO = "ShankarAI"
    
    # MLflow
    MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
    
    # Model Configuration
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"
    CHAT_MODEL = "gpt-3.5-turbo"  # Placeholder for future integration

settings = Settings()