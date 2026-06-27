"""Weather data from OpenWeatherMap API."""

import requests

from config import Config
from logger import get_logger

log = get_logger(__name__)


class WeatherService:
    """Fetches current weather data from OpenWeatherMap."""

    @staticmethod
    def get(city: str | None = None) -> str:
        """Return a weather summary for the given city.

        Args:
            city: City name. Falls back to ``Config.DEFAULT_CITY``.

        Returns:
            A formatted weather string or an error message.
        """
        city = city or Config.DEFAULT_CITY
        if not Config.OPENWEATHER_API_KEY:
            msg = "OpenWeatherMap API key is not configured."
            log.warning(msg)
            return msg

        params = {
            "q": city,
            "appid": Config.OPENWEATHER_API_KEY,
            "units": "metric",
        }
        try:
            resp = requests.get(Config.WEATHER_URL, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            temp = data["main"]["temp"]
            feels = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            desc = data["weather"][0]["description"]
            msg = (
                f"Weather in {city}: {desc}, {temp} degrees Celsius "
                f"(feels like {feels}), humidity {humidity}%."
            )
            log.info(msg)
            return msg
        except requests.ConnectionError:
            msg = "No internet connection. Cannot fetch weather data."
            log.error(msg)
            return msg
        except requests.HTTPError as exc:
            log.error("Weather API HTTP error: %s", exc)
            return f"Weather API error: {exc}"
        except Exception as exc:
            log.error("Weather fetch failed: %s", exc)
            return f"Could not retrieve weather data: {exc}"
