"""Application configuration loaded from environment variables."""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # App
    APP_NAME: str = "AI Crop Doctor"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    SECRET_KEY: str = "change-me-in-production"

    # Database
    DATABASE_URL: str = "sqlite:///./data/cropdoctor.db"

    # CORS
    ALLOWED_ORIGINS: List[str] = ["*"]

    # ML Model
    MODEL_PATH: str = "data/models/crop_disease_v1.tflite"
    MODEL_INPUT_SIZE: int = 224
    CONFIDENCE_THRESHOLD: float = 0.65

    # Storage
    UPLOAD_DIR: str = "data/raw"
    MAX_IMAGE_SIZE_MB: int = 10

    # Supported crops and diseases mapping
    SUPPORTED_CROPS: List[str] = [
        "cassava", "maize", "rice", "tomato", "yam",
        "cowpea", "pepper", "plantain", "cocoa", "soybean",
        "sorghum", "millet", "groundnut", "melon", "okra",
    ]

    # Outbreak mapping
    OUTBREAK_ALERT_THRESHOLD: int = 5  # Min reports to trigger alert
    OUTBREAK_RADIUS_KM: float = 25.0   # Clustering radius

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
