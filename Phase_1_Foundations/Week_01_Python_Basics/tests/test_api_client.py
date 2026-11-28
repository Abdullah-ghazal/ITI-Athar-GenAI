"""Offline unit tests for the WeatherAPI client."""

import unittest
from unittest.mock import Mock, patch

import requests

from weather_app.api_client import (
    BASE_URL,
    DEFAULT_TIMEOUT_SECONDS,
    WeatherAPIError,
    fetch_weather_json,
)


class TestApiClient(unittest.TestCase):
    """Tests for fetch_weather_json using mocked HTTP requests."""

    @patch("weather_app.api_client.requests.get")
    def test_successful_response_returns_parsed_json(self, mock_get: Mock) -> None:
        expected_payload = {
            "location": {"name": "Cairo", "country": "Egypt"},
            "current": {"temp_c": 25.0},
        }
        mock_response = Mock()
        mock_response.json.return_value = expected_payload
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = fetch_weather_json(city="Cairo", api_key="test-key")

        self.assertEqual(result, expected_payload)
        mock_get.assert_called_once_with(
            BASE_URL,
            params={"key": "test-key", "q": "Cairo"},
            timeout=DEFAULT_TIMEOUT_SECONDS,
        )

    @patch("weather_app.api_client.requests.get")
    def test_http_error_raises_weather_api_error(self, mock_get: Mock) -> None:
        mock_response = Mock()
        mock_response.status_code = 400
        http_error = requests.exceptions.HTTPError("Bad Request", response=mock_response)
        mock_response.raise_for_status.side_effect = http_error
        mock_get.return_value = mock_response

        with self.assertRaises(WeatherAPIError) as ctx:
            fetch_weather_json(city="NoSuchCity", api_key="test-key")

        self.assertIn("400", str(ctx.exception))
        self.assertNotIn("test-key", str(ctx.exception))

    @patch("weather_app.api_client.requests.get")
    def test_timeout_raises_weather_api_error(self, mock_get: Mock) -> None:
        mock_get.side_effect = requests.exceptions.Timeout("Timed out")

        with self.assertRaises(WeatherAPIError) as ctx:
            fetch_weather_json(city="Cairo", api_key="test-key")

        self.assertIn("timed out", str(ctx.exception).lower())

    @patch("weather_app.api_client.requests.get")
    def test_connection_error_raises_weather_api_error(self, mock_get: Mock) -> None:
        mock_get.side_effect = requests.exceptions.ConnectionError("Network down")

        with self.assertRaises(WeatherAPIError) as ctx:
            fetch_weather_json(city="Cairo", api_key="test-key")

        self.assertIn("connect", str(ctx.exception).lower())

    @patch("weather_app.api_client.requests.get")
    def test_invalid_json_raises_weather_api_error(self, mock_get: Mock) -> None:
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.side_effect = ValueError("Invalid JSON")
        mock_get.return_value = mock_response

        with self.assertRaises(WeatherAPIError) as ctx:
            fetch_weather_json(city="Cairo", api_key="test-key")

        self.assertIn("json", str(ctx.exception).lower())


if __name__ == "__main__":
    unittest.main()
