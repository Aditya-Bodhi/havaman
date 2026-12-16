import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
import yaml

RETRIES = 3


def fetch_city(api_url, city):
    params = {
        "latitude": city["lat"],
        "longitude": city["lon"],
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation",
        "timezone": "Asia/Kolkata",
    }

    for attempt in range(1, RETRIES + 1):
        try:
            response = requests.get(api_url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as error:
            if attempt == RETRIES:
                raise
            wait = 2 ** attempt
            print(f"{city['name']}: attempt {attempt} failed "
                  f"({type(error).__name__}), retrying in {wait}s")
            time.sleep(wait)


def main():
    config = yaml.safe_load(Path("config/config.yaml").read_text())
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    out_dir = Path("data/raw")
    out_dir.mkdir(parents=True, exist_ok=True)

    for city in config["cities"]:
        data = fetch_city(config["api_url"], city)
        file_path = out_dir / f"{city['name']}_{stamp}.json"
        file_path.write_text(json.dumps(data, indent=2))
        print(f"Saved {file_path}")


if __name__ == "__main__":
    main()