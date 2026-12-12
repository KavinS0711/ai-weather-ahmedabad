<picture><source media="(prefers-color-scheme: dark)" srcset="https://nextwork.ai/static/nextwork-logo-paper.svg" /><img src="https://nextwork.ai/static/nextwork-logo-leather.svg" alt="NextWork" width="300" /></picture>

# AI vs Physics Weather Forecast: Ahmedabad

Does an AI weather model beat a traditional physics simulation? This project pits **ECMWF's AIFS** (a machine-learning forecast model) against **ECMWF's IFS** (the physics-based model it was trained to imitate) for **Ahmedabad, India**, then charts the two forecasts side by side and scores both against what the weather actually did.

**Project Link:** [View Project](https://nextwork.ai/projects/76ed1ed2-ac51-443e-9969-777170049999) · **Author:** Kavin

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

Weather data by [Open-Meteo.com](https://open-meteo.com/), forecasts by [ECMWF](https://www.ecmwf.int/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Raw GRIB files come from [ECMWF Open Data](https://www.ecmwf.int/en/forecasts/datasets/open-data). Built as part of a [NextWork](https://nextwork.ai/) project.

---

# Project Write-up

![](https://nextwork.ai/kavin-s/uploads/76ed1ed2-ac51-443e-9969-777170049999_g37xowgi)

## Defining My AI Weather Forecast Experiment

### City and forecasting question

I plan to test ECMWF's AI Forecast system using the IFS physics-based model as a benchmark to analyze which performs better.

## Preparing a Reproducible Weather Analysis Workspace

### Setting up Python and Claude Code

In this step, I'm setting up Python and Claude Code.

### Verified Python environment

I ran python3 --version and Terminal reported version 3.15.2

![Preparing a Reproducible Weather Analysis Workspace](https://nextwork.ai/kavin-s/uploads/76ed1ed2-ac51-443e-9969-777170049999_f7w34ynt)

## Selecting a Location for Forecast Analysis

### Building a city lookup workflow

In this step, I'm setting up Requests and Matplotlib to find the city I want to work with.

### Choosing the correct geographic match

I learned that the location choice matters because there are multiple cities in different parts of the world with the exact same name.

![Selecting a Location for Forecast Analysis](https://nextwork.ai/kavin-s/uploads/76ed1ed2-ac51-443e-9969-777170049999_ssxagcr7)

## Retrieving AI and Physics Weather Forecasts

### Calling the forecast API

In this step, I'm setting up the AI and the Physics forecasts so that I can compare and analyze them.

### Prediction before comparing models

I predict the models will agree within a 1-degree difference.

![Retrieving AI and Physics Weather Forecasts](https://nextwork.ai/kavin-s/uploads/76ed1ed2-ac51-443e-9969-777170049999_2otqjiwa)

## Visualizing a Week of Model Differences

### Creating an attributed seven-day chart

In this step, I'm creating a graphical representation of the data forecasted through the 2 methods so that I can better analyze and pinpoint the largest difference.

### Finding the widest forecast gap

I found the widest gap on Wednesday, 16th December 2026.

## Evaluating Forecast Accuracy Against Historical Weather

### Scoring three-day-ahead forecasts

In this step, I'm comparing the predicted data from each model with the real-world data to evaluate both models.

### Interpreting mean absolute error

I interpreted the average miss by the AI model as a measure of how different the weather trend was from what might have been expected if predicted using past data.

For the physics model, the average miss tells me how far off the real life temperature from the physics simulation that was run.

![Evaluating Forecast Accuracy Against Historical Weather](https://nextwork.ai/kavin-s/uploads/76ed1ed2-ac51-443e-9969-777170049999_sp0q590e)

## Reading Matched ECMWF Forecast Files

![Reading Matched ECMWF Forecast Files](https://nextwork.ai/kavin-s/uploads/76ed1ed2-ac51-443e-9969-777170049999_9btpjs4q)

## Reflecting on My Weather Forecasting Skills

### Tools and concepts applied

I learned to pull weather data from web APIs with Python and turn it into tables, charts, and a fair score.

### Project challenge and completion time

This project took me approximately 1 hour.

### Next learning goal

I did this project today to learn how to import and analyze such weather data.
