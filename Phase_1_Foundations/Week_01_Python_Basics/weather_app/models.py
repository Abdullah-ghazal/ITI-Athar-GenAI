"""Data models and JSON validation."""

from dataclasses import dataclass
from typing import Any


class WeatherDataError(Exception):
    """Raised when API response data is invalid."""


@dataclass(frozen=True)
class WeatherData:
    """Structured weather data extracted from a WeatherAPI response."""

    city: str
    country: str
    temperature: float
    feels_like: float
    humidity: int
    description: str
    wind_speed: float

    @classmethod
    def from_api_response(cls, payload: dict[str, Any]) -> "WeatherData":
        """Validate and convert a WeatherAPI JSON dictionary into WeatherData."""
        try:
            location = payload["location"]
            current = payload["current"]
            condition = current["condition"]
            return cls(
                city=str(location["name"]).strip(),
                country=str(location["country"]).strip(),
                temperature=float(current["temp_c"]),
                feels_like=float(current["feelslike_c"]),
                humidity=int(current["humidity"]),
                description=str(condition["text"]).strip(),
                wind_speed=float(current["wind_kph"]),
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise WeatherDataError(
                "Invalid or incomplete WeatherAPI response."
            ) from exc
