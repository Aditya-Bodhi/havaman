# Data Dictionary

## Table: `weather_observations`

Each row is one weather reading for one city at one point in time.

| Column | Type | Description |
|---|---|---|
| `id` | SERIAL (integer) | Auto-generated unique ID for the row |
| `city` | TEXT | City name, taken from `config/config.yaml` (e.g. Mumbai) |
| `observed_at` | TIMESTAMP | Local time of the reading (Asia/Kolkata), as reported by the API |
| `temperature_c` | REAL | Air temperature at 2 m above ground, in °C |
| `humidity_pct` | REAL | Relative humidity at 2 m, in % |
| `wind_speed_kmh` | REAL | Wind speed at 10 m above ground, in km/h |
| `precipitation_mm` | REAL | Precipitation (rain, showers, snow) in the current period, in mm |

## Constraints

- `UNIQUE (city, observed_at)`: the same city can't have two rows for the same time, which prevents duplicates when the pipeline runs more than once.
- `city` and `observed_at` cannot be empty.

## Source

Values come from the `current` section of the Open-Meteo forecast API response. See `sample_data/raw_example_bengaluru.json` for an example, and `sample_data/weather_clean_sample.csv` for the cleaned version.