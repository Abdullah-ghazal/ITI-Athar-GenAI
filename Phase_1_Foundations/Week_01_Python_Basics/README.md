# Weather CLI App — Lab Assignment 1

A small Python command-line application that fetches current weather data for a city from WeatherAPI (`https://api.weatherapi.com/v1/current.json`), validates and models the JSON response in a custom `WeatherData` class, and prints a formatted summary.

## Data Flow

```text
CLI → Configuration → API Client → JSON → WeatherData → Formatter → Terminal
```

1. **CLI (`main.py` / `__main__.py`)**: Parses the optional `city` argument (defaults to `Cairo`).
2. **Configuration (`config.py`)**: Loads `.env` with `python-dotenv` and reads `WEATHER_API_KEY` via `os.getenv`.
3. **API Client (`api_client.py`)**: Sends an HTTP `GET` request to WeatherAPI with `requests.get(...)`, query parameters (`key`, `q`), and a finite timeout, then parses the JSON body.
4. **Data Model (`models.py`)**: Validates required fields and converts the JSON dictionary into a `WeatherData` object.
5. **Formatter (`formatter.py`)**: Formats the `WeatherData` object into a readable terminal summary.

## Prerequisites

- Python 3.10+ (verified with Python 3.12.3)
- A WeatherAPI key (free tier is sufficient)

## Setup

### 1. Create and activate the virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure `.env`

Copy `.env.example` to `.env` (or edit the existing `.env` file) and add your WeatherAPI key:

```env
WEATHER_API_KEY=your_actual_api_key_here
```

> **Security Warning:** `.env` is excluded by `.gitignore`, but `.env` is a plain local file—not encryption. Never commit `.env` to Git, paste your API key into code, or share it publicly.

## Running the Application

Run from the `Week_01_Python_Basics` directory with `.venv` activated:

```bash
python -m weather_app Cairo
```

Or omit the city to use the default (`Cairo`):

```bash
python -m weather_app
```

View CLI help:

```bash
python -m weather_app --help
```

## Running Tests

All unit tests run offline using `unittest` and `unittest.mock` (no API key or internet connection required):

```bash
python -m unittest discover -s tests -v
```

## Project Files

| File | Purpose |
|---|---|
| `weather_app/__init__.py` | Marks `weather_app` as a Python package. |
| `weather_app/__main__.py` | Enables running the package via `python -m weather_app`. |
| `weather_app/main.py` | Parses CLI arguments, coordinates the workflow, and handles user-facing errors cleanly. |
| `weather_app/config.py` | Loads `.env` and validates `WEATHER_API_KEY`. |
| `weather_app/api_client.py` | Sends the HTTP `GET` request to WeatherAPI and handles HTTP, network, and JSON errors. |
| `weather_app/models.py` | Defines `WeatherData` and validates/maps WeatherAPI JSON fields into the class. |
| `weather_app/formatter.py` | Formats `WeatherData` into a readable terminal summary (`km/h` wind speed). |
| `tests/test_models.py` | Tests `WeatherData` mapping and missing/malformed field validation. |
| `tests/test_formatter.py` | Tests terminal summary formatting. |
| `tests/test_api_client.py` | Tests mocked HTTP success, HTTP errors, timeouts, connection errors, and invalid JSON. |
| `.env.example` | Safe template showing the required `WEATHER_API_KEY` variable. |
| `.env` | Local-only file storing your API key (ignored by Git). |
| `.gitignore` | Excludes `.env`, `.venv/`, `__pycache__/`, and `*.py[cod]`. |
| `requirements.txt` | Lists external dependencies (`requests`, `python-dotenv`). |

## Official Assignment Requirements Checklist

- [x] **API Integration**: Sends an HTTP `GET` request to WeatherAPI via `requests.get` with a finite timeout.
- [x] **JSON Parsing**: Parses the HTTP response body as JSON and handles invalid JSON errors.
- [x] **Class Implementation**: Stores validated fields in the custom `WeatherData` class (`models.py`).
- [x] **Formatted Output**: Displays a clean terminal summary via `format_weather_summary` (`formatter.py`).
- [x] **Virtual Environment**: Configured to run inside `.venv`.
- [x] **Environment Variables**: Reads `WEATHER_API_KEY` from `.env` using `python-dotenv` and `os.getenv`.
