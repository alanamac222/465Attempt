import requests

# Richmond, VA
LATITUDE = 37
LONGITUDE = -77


def get_current_weather(latitude, longitude):
    """Ask Open-Meteo for the current weather at a location."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
    }
    response = requests.get(url, params=params)
    return response.json()


def main():
    data = get_current_weather(LATITUDE, LONGITUDE)
    current = data["current"]
    print("Current weather:")
    print(f"  Temperature: {current['temperature_2m']}°C")
    print(f"  Wind speed:  {current['wind_speed_10m']} km/h")


if __name__ == "__main__":
    main()
