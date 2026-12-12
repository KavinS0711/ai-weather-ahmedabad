"""Look up a city with the Open-Meteo geocoding API and save it to city.json."""

import json
import sys
from pathlib import Path

import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
OUTPUT_FILE = Path(__file__).with_name("city.json")
MAX_RESULTS = 5


def search_cities(name):
    response = requests.get(
        GEOCODING_URL,
        params={"name": name, "count": MAX_RESULTS, "language": "en", "format": "json"},
        timeout=10,
    )
    response.raise_for_status()
    return response.json().get("results", [])


def describe(place):
    parts = [place["name"]]
    if place.get("admin1"):
        parts.append(place["admin1"])
    parts.append(place.get("country", "unknown country"))
    return ", ".join(parts)


def choose(results):
    for i, place in enumerate(results, start=1):
        print(f"  {i}. {describe(place)}  ({place['latitude']:.4f}, {place['longitude']:.4f})")
    while True:
        answer = input(f"Pick a number (1-{len(results)}): ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(results):
            return results[int(answer) - 1]
        print("That's not one of the options, try again.")


def main():
    while True:
        name = input("Enter your city: ").strip()
        if not name:
            print("Please type a city name.")
            continue
        try:
            results = search_cities(name)
        except requests.RequestException as err:
            print(f"Couldn't reach the geocoding service: {err}")
            sys.exit(1)
        if results:
            break
        print(f"No matches for '{name}'. Try another spelling.")

    place = choose(results)
    city = {
        "name": place["name"],
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "timezone": place.get("timezone", "auto"),
    }
    OUTPUT_FILE.write_text(json.dumps(city, indent=2), encoding="utf-8")
    print(f"Saved {describe(place)} to {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
