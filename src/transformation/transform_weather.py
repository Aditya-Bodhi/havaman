import json
from pathlib import Path

import pandas as pd


def main():
    raw_dir = Path("data/raw")
    rows = []

    for file_path in raw_dir.glob("*.json"):
        data = json.loads(file_path.read_text())
        current = data["current"]
        rows.append({
            "city": file_path.stem.split("_")[0],
            "observed_at": current["time"],
            "temperature_c": current["temperature_2m"],
            "humidity_pct": current["relative_humidity_2m"],
            "wind_speed_kmh": current["wind_speed_10m"],
            "precipitation_mm": current["precipitation"],
        })

    df = pd.DataFrame(rows)
    df["observed_at"] = pd.to_datetime(df["observed_at"])
    df = df.drop_duplicates(subset=["city", "observed_at"])
    df = df.sort_values(["city", "observed_at"])

    out_dir = Path("data/processed")
    out_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_dir / "weather_clean.csv", index=False)

    print(df)


if __name__ == "__main__":
    main()