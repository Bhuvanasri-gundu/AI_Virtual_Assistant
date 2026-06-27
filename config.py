"""Centralized configuration loaded from environment variables."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration sourced from .env file."""

    BASE_DIR: Path = Path(__file__).resolve().parent
    LOG_DIR: Path = BASE_DIR / "logs"
    ASSETS_DIR: Path = BASE_DIR / "assets"

    OPENWEATHER_API_KEY: str = os.getenv("OPENWEATHER_API_KEY", "")
    NEWS_API_KEY: str = os.getenv("NEWS_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    DEFAULT_CITY: str = os.getenv("DEFAULT_CITY", "London")
    MUSIC_DIR: str = os.getenv("MUSIC_DIR", "")

    WEATHER_URL: str = "https://api.openweathermap.org/data/2.5/weather"
    NEWS_URL: str = "https://newsapi.org/v2/top-headlines"

    SPEECH_RATE: int = 170
    SPEECH_VOLUME: float = 1.0

    @classmethod
    def ensure_dirs(cls) -> None:
        """Create required directories if they do not exist."""
        cls.LOG_DIR.mkdir(exist_ok=True)
        cls.ASSETS_DIR.mkdir(exist_ok=True)
