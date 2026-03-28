import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

class Settings:
    # Database
    DB_NAME: str = os.getenv("DB_NAME")
    DB_USER: str = os.getenv("DB_USER")
    DB_PASS: str = os.getenv("DB_PASS")
    DB_HOST: str = os.getenv("DB_HOST")
    DB_PORT: str = os.getenv("DB_PORT")

    # Security
    # SECRET_TOKEN: str = os.getenv("SECRET_TOKEN", "secret123")

    # Firebase
    FIREBASE_CREDENTIALS: str = os.getenv("FIREBASE_CREDENTIALS", "firebase.json")

# Create global settings object
settings = Settings()