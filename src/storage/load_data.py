import os

import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv()

INSERT_SQL = """
INSERT INTO weather_observations
    (city, observed_at, temperature_c, humidity_pct, wind_speed_kmh, precipitation_mm)
VALUES (%s, %s, %s, %s, %s, %s)
ON CONFLICT (city, observed_at) DO NOTHING;
"""


def main():
    df = pd.read_csv("data/processed/weather_clean.csv")

    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    ) as conn:
        with conn.cursor() as cur:
            for row in df.itertuples(index=False):
                cur.execute(INSERT_SQL, (
                    row.city,
                    row.observed_at,
                    row.temperature_c,
                    row.humidity_pct,
                    row.wind_speed_kmh,
                    row.precipitation_mm,
                ))
            count = cur.execute("SELECT COUNT(*) FROM weather_observations").fetchone()[0]

    print(f"Done. The table now has {count} rows.")


if __name__ == "__main__":
    main()