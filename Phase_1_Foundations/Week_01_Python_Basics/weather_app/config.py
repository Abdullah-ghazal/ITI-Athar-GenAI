"""Application configuration."""

import os
from pathlib import Path

from dotenv import load_dotenv

ENV_FILE = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_FILE)


class ConfigError(Exception):
    """Raised when required configuration is missing."""


def load_api_key() -> str:
    """Load the WeatherAPI key from the environment or .env file."""
    load_dotenv(ENV_FILE)
    api_key = os.getenv("WEATHER_API_KEY", "").strip()
    if not api_key:
        raise ConfigError("WEATHER_API_KEY is missing. Check your .env file.")
    return api_key
