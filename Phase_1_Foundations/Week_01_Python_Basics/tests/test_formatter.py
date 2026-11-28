"""Unit tests for terminal weather formatting."""

import unittest

from weather_app.formatter import format_weather_summary
from weather_app.models import WeatherData


class TestFormatter(unittest.TestCase):
    """Tests for format_weather_summary."""

    def test_summary_contains_expected_fields(self) -> None:
        weather = WeatherData(
            city="Cairo",
            country="Egypt",
            temperature=24.5,
            feels_like=25.0,
            humidity=48,
            description="Sunny",
            wind_speed=13.0,
        )

        output = format_weather_summary(weather)

        self.assertIn("Cairo, Egypt", output)
        self.assertIn("24.5 °C", output)
        self.assertIn("25.0 °C", output)
        self.assertIn("48%", output)
        self.assertIn("Sunny", output)
        self.assertIn("13.0 km/h", output)


if __name__ == "__main__":
    unittest.main()
