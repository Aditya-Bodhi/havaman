import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS weather_observations (
    id SERIAL PRIMARY KEY,
    city TEXT NOT NULL,
    observed_at TIMESTAMP NOT NULL,
    temperature_c REAL,
    humidity_pct REAL,
    wind_speed_kmh REAL,
    precipitation_mm REAL,
    UNIQUE (city, observed_at)
);
"""


def main():
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    ) as conn:
        conn.execute(CREATE_TABLE_SQL)
    print("Table weather_observations is ready.")


if __name__ == "__main__":
    main()