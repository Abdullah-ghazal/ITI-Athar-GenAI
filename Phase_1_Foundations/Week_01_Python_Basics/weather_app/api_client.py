"""WeatherAPI HTTP client."""

from typing import Any

import requests

BASE_URL = "https://api.weatherapi.com/v1/current.json"
DEFAULT_TIMEOUT_SECONDS = 10


class WeatherAPIError(Exception):
    """Raised when the weather API request fails."""


def fetch_weather_json(
    city: str,
    api_key: str,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    """Fetch current weather JSON for a city from WeatherAPI."""
    cleaned_city = city.strip()
    if not cleaned_city:
        raise WeatherAPIError("City name cannot be empty.")

    params = {
        "key": api_key,
        "q": cleaned_city,
    }
    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=timeout,
        )
        response.raise_for_status()
    except requests.exceptions.Timeout as exc:
        raise WeatherAPIError("Weather API request timed out.") from exc
    except requests.exceptions.ConnectionError as exc:
        raise WeatherAPIError(
            "Could not connect to WeatherAPI. Check your internet connection."
        ) from exc
    except requests.exceptions.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else None
        if status_code in (401, 403):
            raise WeatherAPIError(
                f"Invalid or unauthorized WeatherAPI key (HTTP {status_code})."
            ) from exc
        if status_code == 400:
            raise WeatherAPIError(
                f"WeatherAPI rejected the request for '{cleaned_city}' (HTTP 400)."
            ) from exc
        raise WeatherAPIError(
            f"Weather API returned an HTTP error (status {status_code})."
        ) from exc
    except requests.RequestException as exc:
        raise WeatherAPIError("Weather API request failed.") from exc

    try:
        data = response.json()
    except ValueError as exc:
        raise WeatherAPIError("Weather API returned invalid JSON.") from exc

    if not isinstance(data, dict):
        raise WeatherAPIError("Unexpected JSON format returned by WeatherAPI.")

    return data
