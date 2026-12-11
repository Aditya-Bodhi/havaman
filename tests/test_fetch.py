from pathlib import Path

import pytest
import yaml

from ingestion import fetch_weather


class FakeResponse:
    def __init__(self, payload, fail=False):
        self.payload = payload
        self.fail = fail

    def raise_for_status(self):
        if self.fail:
            raise RuntimeError("API error")

    def json(self):
        return self.payload


def test_fetch_city_returns_api_data_and_sends_coordinates(monkeypatch):
    captured = {}

    def fake_get(url, params, timeout):
        captured["url"] = url
        captured["params"] = params
        return FakeResponse({"current": {"temperature_2m": 25.0}})

    monkeypatch.setattr(fetch_weather.requests, "get", fake_get)

    city = {"name": "Pune", "lat": 18.5204, "lon": 73.8567}
    result = fetch_weather.fetch_city("https://example.com/api", city)

    assert result == {"current": {"temperature_2m": 25.0}}
    assert captured["url"] == "https://example.com/api"
    assert captured["params"]["latitude"] == 18.5204
    assert captured["params"]["longitude"] == 73.8567


def test_fetch_city_raises_when_api_fails(monkeypatch):
    def fake_get(url, params, timeout):
        return FakeResponse({}, fail=True)

    monkeypatch.setattr(fetch_weather.requests, "get", fake_get)

    city = {"name": "Pune", "lat": 18.5204, "lon": 73.8567}
    with pytest.raises(RuntimeError):
        fetch_weather.fetch_city("https://example.com/api", city)


def test_config_has_api_url_and_valid_cities():
    config = yaml.safe_load(Path("config/config.yaml").read_text())

    assert config["api_url"].startswith("https://")
    assert len(config["cities"]) > 0

    for city in config["cities"]:
        assert city["name"]
        assert -90 <= city["lat"] <= 90
        assert -180 <= city["lon"] <= 180