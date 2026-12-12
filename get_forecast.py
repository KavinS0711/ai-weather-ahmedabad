"""Fetch a 7-day forecast from two ECMWF models and compare them for tomorrow."""

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
HERE = Path(__file__).parent
CITY_FILE = HERE / "city.json"
OUTPUT_FILE = HERE / "forecast.json"

AI_MODEL = "ecmwf_aifs025_single"
PHYSICS_MODEL = "ecmwf_ifs025"


def load_city():
    if not CITY_FILE.exists():
        sys.exit("city.json not found. Run find_city.py first.")
    return json.loads(CITY_FILE.read_text(encoding="utf-8"))


def fetch_forecast(city):
    response = requests.get(
        FORECAST_URL,
        params={
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "hourly": "temperature_2m",
            "models": f"{AI_MODEL},{PHYSICS_MODEL}",
            "forecast_days": 7,
            "timezone": "auto",
        },
        timeout=15,
    )
    response.raise_for_status()
    return response.json()


def fmt(value):
    return f"{value:.1f}" if value is not None else "n/a"


def print_tomorrow(data):
    hourly = data["hourly"]
    # With several models, every key gets the model name as a suffix.
    unit = data["hourly_units"][f"temperature_2m_{PHYSICS_MODEL}"]
    ai = hourly[f"temperature_2m_{AI_MODEL}"]
    physics = hourly[f"temperature_2m_{PHYSICS_MODEL}"]

    # Times come back in the city's local time, so work out "tomorrow" there too.
    local_now = datetime.now(timezone.utc) + timedelta(seconds=data["utc_offset_seconds"])
    tomorrow = (local_now + timedelta(days=1)).date()

    print(f"Tomorrow ({tomorrow:%A %d %B}), temperature in {unit}:\n")
    print(f"{'Time':<6} {'AI (AIFS)':>10} {'Physics (IFS)':>14} {'Difference':>11}")
    print("-" * 44)
    for time_str, ai_temp, phys_temp in zip(hourly["time"], ai, physics):
        moment = datetime.fromisoformat(time_str)
        if moment.date() != tomorrow or moment.hour % 6 != 0:
            continue
        if ai_temp is not None and phys_temp is not None:
            diff = f"{ai_temp - phys_temp:+.1f}"
        else:
            diff = "n/a"
        print(f"{moment:%H:%M}  {fmt(ai_temp):>10} {fmt(phys_temp):>14} {diff:>11}")
    print("\nDifference = AI minus physics.")


def main():
    city = load_city()
    try:
        data = fetch_forecast(city)
    except requests.RequestException as err:
        sys.exit(f"Couldn't get the forecast: {err}")

    OUTPUT_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Saved the 7-day forecast for {city['name']} to {OUTPUT_FILE.name}\n")
    print_tomorrow(data)


if __name__ == "__main__":
    main()
