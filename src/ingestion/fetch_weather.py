import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 19.0728,
    "longitude": 72.8826,
    "hourly": "temperature_2m,relative_humidity_2m,precipitation_probability",
    "timezone": "Asia/Kolkata",
}

response = requests.get(url, params=params)

print("Status code:", response.status_code)

data = response.json()
print("Keys:", list(data.keys()))