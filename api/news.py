"""News headlines from NewsAPI."""

import requests

from config import Config
from logger import get_logger

log = get_logger(__name__)


class NewsService:
    """Fetches top headlines from NewsAPI."""

    @staticmethod
    def headlines(country: str = "us", count: int = 5) -> str:
        """Return the top news headlines.

        Args:
            country: ISO 3166-1 country code.
            count: Number of headlines to return.

        Returns:
            Numbered list of headlines or an error message.
        """
        if not Config.NEWS_API_KEY:
            msg = "NewsAPI key is not configured."
            log.warning(msg)
            return msg

        params = {
            "country": country,
            "pageSize": count,
            "apiKey": Config.NEWS_API_KEY,
        }
        try:
            resp = requests.get(Config.NEWS_URL, params=params, timeout=10)
            resp.raise_for_status()
            articles = resp.json().get("articles", [])
            if not articles:
                return "No news articles found."
            lines = [f"{i}. {a['title']}" for i, a in enumerate(articles, 1)]
            result = "Here are the top headlines:\n" + "\n".join(lines)
            log.info("Fetched %d headlines.", len(articles))
            return result
        except requests.ConnectionError:
            msg = "No internet connection. Cannot fetch news."
            log.error(msg)
            return msg
        except requests.HTTPError as exc:
            log.error("News API HTTP error: %s", exc)
            return f"News API error: {exc}"
        except Exception as exc:
            log.error("News fetch failed: %s", exc)
            return f"Could not retrieve news: {exc}"
