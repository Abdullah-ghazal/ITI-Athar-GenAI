"""CLI entry point and application coordinator."""

import argparse
import sys
from collections.abc import Sequence

from weather_app.api_client import WeatherAPIError, fetch_weather_json
from weather_app.config import ConfigError, load_api_key
from weather_app.formatter import format_weather_summary
from weather_app.models import WeatherData, WeatherDataError

DEFAULT_CITY = "Cairo"


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="weather_app",
        description="Display current weather using WeatherAPI.",
    )
    parser.add_argument(
        "city",
        nargs="?",
        default=DEFAULT_CITY,
        help=f"City name to query (default: {DEFAULT_CITY}).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the weather CLI workflow and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        api_key = load_api_key()
        payload = fetch_weather_json(
            city=args.city,
            api_key=api_key,
        )
        weather = WeatherData.from_api_response(payload)
    except (ConfigError, WeatherAPIError, WeatherDataError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(format_weather_summary(weather))
    return 0
