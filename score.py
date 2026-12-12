"""Score the AI and physics models: how far off were their 3-day-ahead forecasts?"""

import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

PREVIOUS_RUNS_URL = "https://previous-runs-api.open-meteo.com/v1/forecast"
HISTORICAL_URL = "https://archive-api.open-meteo.com/v1/archive"
CITY_FILE = Path(__file__).with_name("city.json")

MODELS = {
    "ecmwf_aifs025_single": "AI (AIFS)",
    "ecmwf_ifs025": "Physics (IFS)",
}
DAYS = 6
DAYS_AGO = 5  # the historical data needs a few days to arrive


def load_city():
    if not CITY_FILE.exists():
        sys.exit("city.json not found. Run find_city.py first.")
    return json.loads(CITY_FILE.read_text(encoding="utf-8"))


def get_hourly(url, city, start, end, **params):
    response = requests.get(
        url,
        params={
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "timezone": "auto",
            **params,
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["hourly"]


def main():
    city = load_city()

    # "Today" is today in the city, not on this computer.
    today = datetime.now(ZoneInfo(city["timezone"])).date()
    end = today - timedelta(days=DAYS_AGO)
    start = end - timedelta(days=DAYS - 1)

    try:
        forecasts = get_hourly(PREVIOUS_RUNS_URL, city, start, end,
                               hourly="temperature_2m_previous_day3",
                               models=",".join(MODELS))
        actual = get_hourly(HISTORICAL_URL, city, start, end, hourly="temperature_2m")
    except requests.RequestException as err:
        sys.exit(f"Couldn't get the data: {err}")

    observed = dict(zip(actual["time"], actual["temperature_2m"]))
    predicted = {
        model: dict(zip(forecasts["time"], forecasts[f"temperature_2m_previous_day3_{model}"]))
        for model in MODELS
    }

    # Only score hours where both models and the real temperature all have a value,
    # so the two models are judged on exactly the same hours.
    hours = [
        t for t, real in observed.items()
        if real is not None and all(predicted[m].get(t) is not None for m in MODELS)
    ]
    if not hours:
        sys.exit("No hours had data from both models and the historical record.")

    print(f"{city['name']}: 3-day-ahead forecasts vs what happened")
    print(f"{start:%d %b} to {end:%d %b %Y}, {len(hours)} hours compared\n")

    scores = {}
    for model, label in MODELS.items():
        misses = [abs(predicted[model][t] - observed[t]) for t in hours]
        scores[label] = sum(misses) / len(misses)
        print(f"  {label:<14} average miss {scores[label]:.2f}°C")

    best, runner_up = sorted(scores, key=scores.get)
    gap = scores[runner_up] - scores[best]
    print()
    if gap < 0.005:
        print("It's a tie.")
    else:
        print(f"{best} was closer, by {gap:.2f}°C on average.")


if __name__ == "__main__":
    main()
