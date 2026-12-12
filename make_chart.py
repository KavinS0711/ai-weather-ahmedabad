"""Draw the 7-day AI vs physics temperature forecast from forecast.json as forecast.png."""

import json
import sys
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw straight to a file, no window needed
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
CITY_FILE = HERE / "city.json"
FORECAST_FILE = HERE / "forecast.json"
OUTPUT_FILE = HERE / "forecast.png"

AI_MODEL = "ecmwf_aifs025_single"
PHYSICS_MODEL = "ecmwf_ifs025"
CREDIT = "Weather data by Open-Meteo.com, forecasts by ECMWF (CC BY 4.0)"

# Colours: two colourblind-safe series colours plus quiet greys for text and grid.
AI_COLOUR = "#257de0"       # blue
PHYSICS_COLOUR = "#f47230"  # orange
TEXT = "#191919"
TEXT_MUTED = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"


def load_json(path, hint):
    if not path.exists():
        sys.exit(f"{path.name} not found. {hint}")
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    city = load_json(CITY_FILE, "Run find_city.py first.")
    data = load_json(FORECAST_FILE, "Run get_forecast.py first.")

    hourly = data["hourly"]
    times = [datetime.fromisoformat(t) for t in hourly["time"]]
    ai = hourly[f"temperature_2m_{AI_MODEL}"]
    physics = hourly[f"temperature_2m_{PHYSICS_MODEL}"]
    unit = data["hourly_units"][f"temperature_2m_{PHYSICS_MODEL}"]
    # None (missing hours) becomes a gap in the line instead of an error.
    ai = [float("nan") if v is None else v for v in ai]
    physics = [float("nan") if v is None else v for v in physics]

    # The forecast starts at local midnight on the day it was fetched.
    forecast_date = times[0]

    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=150)
    ax.plot(times, ai, color=AI_COLOUR, linewidth=2, label="AI forecast (ECMWF AIFS)")
    ax.plot(times, physics, color=PHYSICS_COLOUR, linewidth=2, linestyle=(0, (5, 2)),
            label="Physics forecast (ECMWF IFS)")

    # Name each line at its right-hand end too, so colour isn't the only clue.
    for series, name, colour in ((ai, "AI", AI_COLOUR), (physics, "Physics", PHYSICS_COLOUR)):
        last = next(((t, v) for t, v in zip(reversed(times), reversed(series)) if v == v), None)
        if last:
            ax.plot(*last, "o", color=colour, markersize=5)
            ax.annotate(f"{name} {last[1]:.1f}{unit}", last, xytext=(8, 0),
                        textcoords="offset points", va="center", fontsize=9, color=TEXT)

    ax.set_title(f"7-day temperature forecast for {city['name']}, made {forecast_date:%d %B %Y}",
                 loc="left", fontsize=14, color=TEXT, pad=14)
    ax.set_ylabel(f"Temperature ({unit})", color=TEXT_MUTED)

    # One tick per day at midnight, labelled like "Sun 13".
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%a %d"))
    ax.xaxis.set_minor_locator(mdates.HourLocator(byhour=[6, 12, 18]))
    ax.set_xlim(times[0], times[-1])

    ax.grid(True, which="major", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
    ax.tick_params(colors=TEXT_MUTED, which="both")

    ax.legend(loc="upper left", frameon=False, fontsize=10, ncols=2,
              bbox_to_anchor=(0, 1.0), labelcolor=TEXT)
    ax.margins(y=0.15)

    fig.text(0.01, 0.01, CREDIT, fontsize=8, color=TEXT_MUTED, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.03, 0.95, 1))
    fig.savefig(OUTPUT_FILE, facecolor="white")
    print(f"Saved the chart to {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
