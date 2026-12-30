# Under the Weather

What weather do I run best in, and does rain stop me from running?

Status: early. This first step joins my 2026 Strava runs with daily weather.

## Plan
1. Join runs and weather (`join_weather.py`)
2. Load the result into BigQuery
3. Find which conditions go with my best pace
4. Add an agent that answers questions about it

## Run it
1. Request your data export from Strava and put `activities.csv` in `data/`.
2. `pip install pandas requests`
3. `python join_weather.py`

`data/` is not uploaded to GitHub, to keep personal data private.

Weather data: [Open-Meteo](https://open-meteo.com/).
