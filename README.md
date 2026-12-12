# AI vs Physics Weather Forecast: Ahmedabad

Does an AI weather model beat a traditional physics simulation? This project pits **ECMWF's AIFS** (a machine-learning forecast model) against **ECMWF's IFS** (the physics-based model it was trained to imitate) for **Ahmedabad, India**, then charts the two forecasts side by side and scores both against what the weather actually did.

![7-day AI vs physics temperature forecast for Ahmedabad](forecast.png)

## What it does

1. **Find the city**: looks up a place name with the Open-Meteo geocoding API and saves the exact coordinates, so you don't end up with the wrong city of the same name.
2. **Fetch both forecasts**: pulls a 7-day hourly 2 m temperature forecast from AIFS and IFS, and prints tomorrow's values side by side.
3. **Chart the week**: draws both forecasts on one colourblind-safe chart to show where the models disagree most.
4. **Score accuracy**: compares each model's 3-day-ahead forecasts with observed temperatures and reports the mean absolute error.
5. **Read the raw data**: downloads ECMWF's own GRIB files for the same forecast run and reads the temperature at the nearest grid point, without any API in between.

## Scripts

| Script | What it does | Output |
|---|---|---|
| `find_city.py` | Interactive city search and pick | `city.json` |
| `get_forecast.py` | 7-day AIFS vs IFS forecast, tomorrow's comparison table | `forecast.json` |
| `make_chart.py` | 7-day temperature chart of both models | `forecast.png` |
| `score.py` | Mean absolute error of 3-day-ahead forecasts vs observations | printed in the terminal |
| `raw_ecmwf.py` | Downloads and reads ECMWF GRIB files for the latest common run | `grib/*.grib2` |

## Quick start

Requires Python 3.10 or later.

```bash
pip install -r requirements.txt

python find_city.py      # pick your city (Ahmedabad is already saved in city.json)
python get_forecast.py   # fetch both forecasts
python make_chart.py     # draw forecast.png
python score.py          # see which model was more accurate
python raw_ecmwf.py      # optional: read the raw GRIB files
```

`raw_ecmwf.py` needs `cfgrib`, which depends on the ecCodes library. If installing it with pip fails, `conda install -c conda-forge cfgrib` is the easiest route.

## Data and credits

Weather data by [Open-Meteo.com](https://open-meteo.com/), forecasts by [ECMWF](https://www.ecmwf.int/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Raw GRIB files come from [ECMWF Open Data](https://www.ecmwf.int/en/forecasts/datasets/open-data).

---

Started from a [NextWork](https://nextwork.ai/projects/76ed1ed2-ac51-443e-9969-777170049999) guided project.
