from transformation.transform_weather import build_dataframe, parse_observation

SAMPLE_RESPONSE = {
    "current": {
        "time": "2026-12-05T18:30",
        "temperature_2m": 27.5,
        "relative_humidity_2m": 72,
        "wind_speed_10m": 11.6,
        "precipitation": 0.0,
    }
}


def test_parse_observation_extracts_fields():
    row = parse_observation(SAMPLE_RESPONSE, "Mumbai")

    assert row["city"] == "Mumbai"
    assert row["observed_at"] == "2026-12-05T18:30"
    assert row["temperature_c"] == 27.5
    assert row["humidity_pct"] == 72
    assert row["wind_speed_kmh"] == 11.6
    assert row["precipitation_mm"] == 0.0


def test_build_dataframe_removes_duplicates():
    row = parse_observation(SAMPLE_RESPONSE, "Mumbai")
    df = build_dataframe([row, row])

    assert len(df) == 1


def test_build_dataframe_converts_time_to_datetime():
    row = parse_observation(SAMPLE_RESPONSE, "Mumbai")
    df = build_dataframe([row])

    assert str(df["observed_at"].dtype).startswith("datetime64")


def test_build_dataframe_sorts_by_city_and_time():
    early = parse_observation(SAMPLE_RESPONSE, "Pune")
    late_response = {"current": {**SAMPLE_RESPONSE["current"], "time": "2026-12-05T19:30"}}
    late = parse_observation(late_response, "Pune")
    other_city = parse_observation(SAMPLE_RESPONSE, "Delhi")

    df = build_dataframe([late, early, other_city])

    assert list(df["city"]) == ["Delhi", "Pune", "Pune"]
    assert df.iloc[1]["observed_at"] < df.iloc[2]["observed_at"]