"""Package entry point for `python -m weather_app`."""

import sys

from weather_app.main import main

if __name__ == "__main__":
    sys.exit(main())
