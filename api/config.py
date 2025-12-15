import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

class Config:
    # App Config
    APP_NAME = os.getenv('APP_NAME', 'FastAPI MongoDB App')
    ENV = os.getenv('ENV', 'development')
    DEBUG = os.getenv('DEBUG', 'True').lower() in ('true', '1', 't')
    
    # MongoDB Config
    MONGO_URL = os.getenv('MONGO_URL', "mongodb+srv://sivakumar:12345@cluster0.wsezdm4.mongodb.net/?appName=Cluster0")
    DB_NAME = os.getenv('DB_NAME', "StudentDB")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
# Create config instance
config = Config()
