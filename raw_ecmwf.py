"""Download ECMWF's own GRIB files for the AI and physics models and read them directly."""

import json
import sys
from datetime import timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import xarray as xr
from ecmwf.opendata import Client

HERE = Path(__file__).parent
CITY_FILE = HERE / "city.json"
GRIB_DIR = HERE / "grib"

MODELS = {"aifs-single": "AI (AIFS)", "ifs": "Physics (IFS)"}
STEP = 24  # hours ahead
REQUEST = {"type": "fc", "param": "2t", "step": STEP}  # 2t = 2 metre temperature


def load_city():
    if not CITY_FILE.exists():
        sys.exit("city.json not found. Run find_city.py first.")
    return json.loads(CITY_FILE.read_text(encoding="utf-8"))


def latest_common_run(clients):
    """The newest run both models have published. AIFS often appears later than IFS."""
    return min(client.latest(**REQUEST) for client in clients.values())


def read_temperature(path, city):
    # indexpath="" stops cfgrib leaving a .idx file next to every GRIB file.
    ds = xr.open_dataset(path, engine="cfgrib", backend_kwargs={"indexpath": ""})
    try:
        # The files cover the whole world on a 0.25° grid; take the nearest point.
        point = ds["t2m"].sel(latitude=city["latitude"], longitude=city["longitude"],
                              method="nearest")
        kelvin = float(point.values)
        return kelvin - 273.15, float(point.latitude), float(point.longitude)
    finally:
        ds.close()


def main():
    city = load_city()
    GRIB_DIR.mkdir(exist_ok=True)

    clients = {model: Client(source="ecmwf", model=model) for model in MODELS}
    run = latest_common_run(clients)
    valid = run + timedelta(hours=STEP)
    local_valid = valid.replace(tzinfo=ZoneInfo("UTC")).astimezone(ZoneInfo(city["timezone"]))

    print(f"Run: {run:%d %b %Y %H:%M} UTC, forecast for {STEP} h later")
    print(f"Valid at {valid:%d %b %H:%M} UTC = {local_valid:%d %b %H:%M} in {city['name']}\n")

    for model, label in MODELS.items():
        target = GRIB_DIR / f"{model}_{run:%Y%m%d%H}_t2m_step{STEP}.grib2"
        if not target.exists():
            print(f"Downloading {label}...")
            clients[model].retrieve(date=run.date(), time=run.hour, target=str(target),
                                    **REQUEST)
        celsius, lat, lon = read_temperature(target, city)
        size_kb = target.stat().st_size / 1024
        print(f"  {label:<14} {celsius:6.1f}°C   at grid point {lat:.2f}, {lon:.2f}   "
              f"file {target.name}: {size_kb:,.0f} KB")


if __name__ == "__main__":
    main()
