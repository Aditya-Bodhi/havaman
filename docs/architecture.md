# Architecture

## Overview

Havaman is a small ETL pipeline with a dashboard on top. It collects live weather data, cleans it, stores the history in PostgreSQL, and displays it in Streamlit.

## Data flow

```
Open-Meteo API
      |
      v
fetch_weather.py       saves one raw JSON file per city to data/raw/
      |
      v
transform_weather.py   cleans the JSON into a table, drop duplicates and impossible values
      |
      v
load_data.py           inserts rows into PostgreSQL (weather_observations)
      |
      v
dashboard/app.py       reads from PostgreSQL and shows charts
```

`src/run_pipeline.py` runs the first three steps in order. Windows Task Scheduler runs it every hour through `run_pipeline.bat`.

## Design decisions

- **Config file for cities:** cities and the API URL live in `config/config.yaml`, so adding a city needs no code change.
- **Raw files are kept:** each API response is saved as JSON before cleaning, so the cleaning step can be re-run if the logic changes.
- **Duplicate protection:** the table has a unique constraint on `(city, observed_at)` and the loader uses `ON CONFLICT DO NOTHING`, so running the pipeline more than once never creates duplicate rows.
- **PostgreSQL for history:** the database keeps the full history, which is what makes trend charts possible.
- **Secrets in `.env`:** database credentials are kept out of the code and out of git.
- **Generated data is not committed:** `data/` is ignored, and `sample_data/` shows what the files look like.
- **Data quality checks:** the transform step drops rows with missing values or readings outside sensible ranges (for example, humidity above 100%), so bad API data never reaches the database. The ranges are defined in `VALID_RANGES` in `transform_weather.py`.

## Limitations

- The scheduled task only runs while the computer is on, awake and logged in, so there can be gaps in the history.
- The API provides a current reading every 15 minutes, but the pipeline runs hourly, so not every reading is captured.