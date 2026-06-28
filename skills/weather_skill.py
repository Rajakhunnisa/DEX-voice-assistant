"""
skills/weather_skill.py
Fetches real-time weather using OpenWeatherMap API.
Parses city name from the user's command.
"""

import logging
import requests
import re
from typing import Optional

logger = logging.getLogger("DEX.WeatherSkill")

TRIGGERS = ["weather", "temperature", "forecast", "rain", "sunny", "hot", "cold"]

class WeatherSkill:
    def __init__(self, config):
        self.config = config
        self.api_key = config.weather_api_key
        self.default_city = config.default_city

    def can_handle(self, text: str) -> bool:
        return any(t in text for t in TRIGGERS)

    def execute(self, text: str) -> str:
        city = self._extract_city(text) or self.default_city
        return self._get_weather(city)

    def _extract_city(self, text: str) -> Optional[str]:
        """Extract city name from phrases like 'weather in Dallas'."""
        patterns = [
            r"weather (?:in|for|at) ([a-zA-Z\s]+)",
            r"temperature (?:in|for|at) ([a-zA-Z\s]+)",
            r"forecast (?:in|for|at) ([a-zA-Z\s]+)",
        ]
        for p in patterns:
            m = re.search(p, text)
            if m:
                return m.group(1).strip().title()
        return None

    def _get_weather(self, city: str) -> str:
        if not self.api_key:
            return f"Weather API is not configured. Please add your OpenWeatherMap key to .env."
        try:
            url = "https://api.openweathermap.org/data/2.5/weather"
            params = {"q": city, "appid": self.api_key, "units": "imperial"}
            resp = requests.get(url, params=params, timeout=5)
            data = resp.json()

            if resp.status_code != 200:
                return f"I couldn't find weather data for {city}."

            desc = data["weather"][0]["description"].capitalize()
            temp = round(data["main"]["temp"])
            feels = round(data["main"]["feels_like"])
            humidity = data["main"]["humidity"]
            return (
                f"In {city}, it's {temp}°F and {desc}. "
                f"Feels like {feels}°F with {humidity}% humidity."
            )
        except requests.Timeout:
            return "The weather service is taking too long. Try again shortly."
        except Exception as e:
            logger.error(f"Weather error: {e}")
            return "I had trouble getting the weather. Please try again."
