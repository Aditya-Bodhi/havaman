from ingestion.fetch_weather import main as fetch
from transformation.transform_weather import main as transform
from storage.create_table import main as create_table
from storage.load_data import main as load


def main():
    print("Step 1/4: Fetching weather data...")
    fetch()

    print("Step 2/4: Cleaning data...")
    transform()

    print("Step 3/4: Making sure the table exists...")
    create_table()

    print("Step 4/4: Loading data into PostgreSQL...")
    load()

    print("Pipeline finished.")


if __name__ == "__main__":
    main()