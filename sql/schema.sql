-- Havaman database schema
-- Same table that src/storage/create_table.py creates.
-- Safe to run more than once.

CREATE TABLE IF NOT EXISTS weather_observations (
    id               SERIAL PRIMARY KEY,
    city             TEXT      NOT NULL,   -- city name from config/config.yaml
    observed_at      TIMESTAMP NOT NULL,   -- local time of the reading (Asia/Kolkata)
    temperature_c    REAL,                 -- air temperature at 2 m, degrees Celsius
    humidity_pct     REAL,                 -- relative humidity at 2 m, percent
    wind_speed_kmh   REAL,                 -- wind speed at 10 m, km/h
    precipitation_mm REAL,                 -- precipitation in the current period, mm
    UNIQUE (city, observed_at)             -- prevents duplicate readings
);