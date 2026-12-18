
import requests


def get_weather():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 28.6139,
        "longitude": 77.2090,
        "current": "temperature_2m,apparent_temperature,relative_humidity_2m,weather_code",
        "timezone": "Asia/Kolkata"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        current = data["current"]

        temperature = current["temperature_2m"]
        feels_like = current["apparent_temperature"]
        weather_code = current["weather_code"]

        weather_conditions = {
            0: ("Clear", "☀️"),
            1: ("Mainly Clear", "🌤️"),
            2: ("Partly Cloudy", "⛅"),
            3: ("Overcast", "☁️"),
            45: ("Fog", "🌫️"),
            48: ("Fog", "🌫️"),
            51: ("Light Drizzle", "🌦️"),
            53: ("Drizzle", "🌦️"),
            55: ("Heavy Drizzle", "🌧️"),
            61: ("Light Rain", "🌦️"),
            63: ("Moderate Rain", "🌧️"),
            65: ("Heavy Rain", "🌧️"),
            71: ("Light Snow", "❄️"),
            73: ("Snow", "❄️"),
            75: ("Heavy Snow", "❄️"),
            80: ("Rain Showers", "🌦️"),
            81: ("Rain Showers", "🌧️"),
            82: ("Heavy Rain Showers", "🌧️"),
            95: ("Thunderstorm", "⛈️"),
            96: ("Thunderstorm", "⛈️"),
            99: ("Thunderstorm", "⛈️")
        }

        condition, icon = weather_conditions.get(
            weather_code,
            ("Unknown", "🌤️")
        )

        return temperature, feels_like, condition, icon

    except (requests.RequestException, KeyError, TypeError, ValueError) as error:
        print("Weather error:", error)
        return None, "Weather unavailable", "⚠️"
