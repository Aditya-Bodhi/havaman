-- Havaman analysis queries
-- Run these in pgAdmin's Query Tool (one at a time) against the havaman database.

-- 1. How much data do we have per city?
SELECT city,
       COUNT(*)         AS readings,
       MIN(observed_at) AS first_reading,
       MAX(observed_at) AS last_reading
FROM weather_observations
GROUP BY city
ORDER BY city;

-- 2. Daily average, minimum and maximum temperature per city
SELECT city,
       observed_at::date                    AS day,
       ROUND(AVG(temperature_c)::numeric, 1) AS avg_temp_c,
       MIN(temperature_c)                   AS min_temp_c,
       MAX(temperature_c)                   AS max_temp_c,
       COUNT(*)                             AS readings
FROM weather_observations
GROUP BY city, day
ORDER BY city, day;

-- 3. Latest reading for every city
SELECT DISTINCT ON (city)
       city, observed_at, temperature_c, humidity_pct, wind_speed_kmh
FROM weather_observations
ORDER BY city, observed_at DESC;

-- 4. Hottest reading ever recorded for each city
SELECT DISTINCT ON (city)
       city, observed_at, temperature_c
FROM weather_observations
ORDER BY city, temperature_c DESC;

-- 5. Gaps in the data: more than 90 minutes between consecutive readings
SELECT city,
       prev_time,
       observed_at,
       observed_at - prev_time AS gap
FROM (
    SELECT city,
           observed_at,
           LAG(observed_at) OVER (PARTITION BY city ORDER BY observed_at) AS prev_time
    FROM weather_observations
) AS t
WHERE observed_at - prev_time > INTERVAL '90 minutes'
ORDER BY gap DESC;