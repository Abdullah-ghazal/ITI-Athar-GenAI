"""Unit tests for WeatherData parsing and validation."""

import unittest

from weather_app.models import WeatherData, WeatherDataError


def make_valid_payload() -> dict:
    """Return a sample WeatherAPI response dictionary."""
    return {
        "location": {
            "name": "Cairo",
            "country": "Egypt",
        },
        "current": {
            "temp_c": 24.5,
            "feelslike_c": 25.0,
            "humidity": 48,
            "condition": {"text": "Sunny"},
            "wind_kph": 13.0,
        },
    }


class TestWeatherData(unittest.TestCase):
    """Tests for WeatherData.from_api_response."""

    def test_valid_json_maps_to_weather_data(self) -> None:
        weather = WeatherData.from_api_response(make_valid_payload())

        self.assertEqual(weather.city, "Cairo")
        self.assertEqual(weather.country, "Egypt")
        self.assertEqual(weather.temperature, 24.5)
        self.assertEqual(weather.feels_like, 25.0)
        self.assertEqual(weather.humidity, 48)
        self.assertEqual(weather.description, "Sunny")
        self.assertEqual(weather.wind_speed, 13.0)

    def test_missing_current_section_raises_error(self) -> None:
        payload = make_valid_payload()
        del payload["current"]

        with self.assertRaises(WeatherDataError):
            WeatherData.from_api_response(payload)

    def test_missing_temperature_raises_error(self) -> None:
        payload = make_valid_payload()
        del payload["current"]["temp_c"]

        with self.assertRaises(WeatherDataError):
            WeatherData.from_api_response(payload)

    def test_missing_condition_raises_error(self) -> None:
        payload = make_valid_payload()
        del payload["current"]["condition"]

        with self.assertRaises(WeatherDataError):
            WeatherData.from_api_response(payload)

    def test_invalid_humidity_type_raises_error(self) -> None:
        payload = make_valid_payload()
        payload["current"]["humidity"] = "48%"

        with self.assertRaises(WeatherDataError):
            WeatherData.from_api_response(payload)


if __name__ == "__main__":
    unittest.main()
