"""Join Strava runs with daily weather. One row per day, so skipped days count too."""
import pandas as pd
import requests

LAT, LON = 33.68, -117.83  # Irvine; change if you mostly run elsewhere
START, END = "2026-01-01", "2026-12-30"
TZ = "America/Los_Angeles"


def load_runs(path="data/activities.csv"):
    df = pd.read_csv(path)
    df = df[df["Activity Type"] == "Run"].copy()
    # The export's dates are in UTC
    when = pd.to_datetime(df["Activity Date"], format="%b %d, %Y, %I:%M:%S %p", utc=True)
    df["date"] = when.dt.tz_convert(TZ).dt.strftime("%Y-%m-%d")
    # The export repeats the "Distance" header; the second one is in meters
    df["miles"] = df["Distance.1"] / 1609.344
    df["minutes"] = df["Moving Time"] / 60
    runs = df.groupby("date", as_index=False)[["miles", "minutes"]].sum()
    runs["pace_min_per_mile"] = runs["minutes"] / runs["miles"]
    return runs


def load_weather():
    r = requests.get(
        "https://archive-api.open-meteo.com/v1/archive",
        params={
            "latitude": LAT, "longitude": LON,
            "start_date": START, "end_date": END,
            "daily": "temperature_2m_max,precipitation_sum,wind_speed_10m_max",
            "temperature_unit": "fahrenheit", "wind_speed_unit": "mph",
            "precipitation_unit": "inch", "timezone": TZ,
        },
        timeout=30,
    )
    r.raise_for_status()
    return pd.DataFrame(r.json()["daily"]).rename(columns={"time": "date"})


def join(weather, runs):
    days = weather.merge(runs, on="date", how="left")
    days["ran"] = days["miles"].notna()
    return days


if __name__ == "__main__":
    days = join(load_weather(), load_runs())
    days.to_csv("data/days.csv", index=False)
    print(f"{days['ran'].sum()} run days out of {len(days)}. Saved data/days.csv")
