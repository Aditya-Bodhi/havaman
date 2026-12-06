# Havaman

A weather data pipeline and dashboard. Havaman collects live weather data for Indian cities, stores the history in PostgreSQL, and displays it in a Streamlit dashboard.

## Project Goals

- Fetch weather data using the Open-Meteo API
- Process the data with Python and pandas
- Store weather records in PostgreSQL
- Build a data pipeline for historical weather analysis
- Visualize current conditions and trends per city

## How It Works

1. **Fetch:** gets current weather for each configured city and saves raw JSON to `data/raw/`
2. **Transform:** cleans the JSON into a tidy table
3. **Store:** loads the data into PostgreSQL, skipping duplicate readings
4. **Dashboard:** a Streamlit app shows the latest conditions and temperature trends

## Project Structure

```
config/              city list and API settings
dashboard/           Streamlit app
src/ingestion/       fetch data from the API
src/transformation/  clean the data
src/storage/         create the table and load data
src/run_pipeline.py  runs the whole pipeline
```

## Setup

1. Clone the repo and create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Create a PostgreSQL database named `havaman`.
3. Create a `.env` file in the project root:
   ```
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=havaman
   DB_USER=postgres
   DB_PASSWORD=your_password_here
   ```

## Usage

Run the pipeline:
```
python src/run_pipeline.py
```

Start the dashboard:
```
streamlit run dashboard/app.py
```

To add a city, add a line to `config/config.yaml` with its name and coordinates.

## Tech Stack

Python, requests, pandas, PostgreSQL (psycopg), Streamlit, Open-Meteo API