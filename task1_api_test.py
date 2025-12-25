import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 49.84,
    "longitude": 24.03,
    "current_weather": True
}

response = requests.get(url, params=params)
data = response.json()

if "current_weather" in data:
    weather = data["current_weather"]
    print(f"Location: {data['latitude']}, {data['longitude']}")
    print(f"Temperature: {weather['temperature']}°C")