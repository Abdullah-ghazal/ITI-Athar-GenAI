"""Terminal formatting for WeatherData objects."""

from weather_app.models import WeatherData


def format_weather_summary(weather: WeatherData) -> str:
    """Format a WeatherData instance as a human-readable terminal summary."""
    lines = [
        f"Weather for {weather.city}, {weather.country}",
        "-" * 32,
        f"Temperature : {weather.temperature:.1f} °C",
        f"Feels like  : {weather.feels_like:.1f} °C",
        f"Humidity    : {weather.humidity}%",
        f"Condition   : {weather.description.capitalize()}",
        f"Wind speed  : {weather.wind_speed:.1f} km/h",
    ]
    return "\n".join(lines)
