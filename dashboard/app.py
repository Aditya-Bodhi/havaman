import os

import pandas as pd
import psycopg
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Havaman", page_icon="🌤️", layout="wide")


@st.cache_data(ttl=300)
def load_data():
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    ) as conn:
        cur = conn.execute(
            "SELECT city, observed_at, temperature_c, humidity_pct, "
            "wind_speed_kmh, precipitation_mm "
            "FROM weather_observations ORDER BY observed_at"
        )
        columns = [col.name for col in cur.description]
        return pd.DataFrame(cur.fetchall(), columns=columns)


st.title("🌤️ Havaman")
st.caption("Live weather for Indian cities")

df = load_data()

latest_time = df["observed_at"].max()
st.caption(f"Last updated: {latest_time:%d %b %Y, %H:%M} (India time)")

all_cities = sorted(df["city"].unique())

# ---------- Sidebar: date range filter ----------
st.sidebar.header("Filters")

min_date = df["observed_at"].min().date()
max_date = df["observed_at"].max().date()

date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

# While the user is still picking the second date, only one date is returned
if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range[0]

filtered = df[
    (df["observed_at"].dt.date >= start_date)
    & (df["observed_at"].dt.date <= end_date)
]

st.sidebar.caption(f"Showing {len(filtered)} of {len(df)} readings")

# ---------- Single city view ----------
st.header("City details")

city = st.selectbox("Choose a city", all_cities)

latest = df[df["city"] == city].iloc[-1]

st.subheader(f"Latest in {city}")
st.caption(f"Observed at {latest['observed_at']}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Temperature", f"{latest['temperature_c']} °C")
col2.metric("Humidity", f"{latest['humidity_pct']:.0f} %")
col3.metric("Wind", f"{latest['wind_speed_kmh']} km/h")
col4.metric("Rain", f"{latest['precipitation_mm']} mm")

st.subheader("Temperature over time")
city_range_df = filtered[filtered["city"] == city]
if city_range_df.empty:
    st.info("No readings for this city in the selected date range.")
else:
    st.line_chart(city_range_df.set_index("observed_at")["temperature_c"])

# ---------- City comparison ----------
st.header("Compare cities")

metrics = {
    "Temperature (°C)": "temperature_c",
    "Humidity (%)": "humidity_pct",
    "Wind speed (km/h)": "wind_speed_kmh",
    "Precipitation (mm)": "precipitation_mm",
}

selected_cities = st.multiselect(
    "Choose cities to compare",
    all_cities,
    default=all_cities[:3],
)
metric_label = st.selectbox("Measurement", list(metrics.keys()))

if not selected_cities:
    st.info("Pick at least one city to see the chart.")
else:
    compare_df = filtered[filtered["city"].isin(selected_cities)]
    if compare_df.empty:
        st.info("No readings for these cities in the selected date range.")
    else:
        chart_data = compare_df.pivot(
            index="observed_at",
            columns="city",
            values=metrics[metric_label],
        )
        st.line_chart(chart_data)

# ---------- Latest readings table ----------
st.header("Latest reading for every city")

latest_all = df.sort_values("observed_at").groupby("city").tail(1)
st.dataframe(latest_all.set_index("city"), use_container_width=True)