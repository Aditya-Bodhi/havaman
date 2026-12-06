import os

import pandas as pd
import psycopg
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Havaman", page_icon="🌤️")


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

city = st.selectbox("Choose a city", sorted(df["city"].unique()))
city_df = df[df["city"] == city]
latest = city_df.iloc[-1]

st.subheader(f"Latest in {city}")
st.caption(f"Observed at {latest['observed_at']}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Temperature", f"{latest['temperature_c']} °C")
col2.metric("Humidity", f"{latest['humidity_pct']:.0f} %")
col3.metric("Wind", f"{latest['wind_speed_kmh']} km/h")
col4.metric("Rain", f"{latest['precipitation_mm']} mm")

st.subheader("Temperature over time")
st.line_chart(city_df.set_index("observed_at")["temperature_c"])