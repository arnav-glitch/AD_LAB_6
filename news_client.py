"""
news_client.py — Fetch news articles from NewsAPI.
"""

import logging
import requests
from config import NEWS_API_KEY

logger = logging.getLogger(__name__)

NEWSAPI_BASE_URL = "https://newsapi.org/v2/everything"


class NewsAPIError(Exception):
    """Custom exception for NewsAPI errors."""

    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(f"[{status_code}] {message}")


def fetch_news(keyword: str, count: int = 10) -> list[dict]:
    """
    Search for recent news articles matching *keyword* and return up to
    *count* results.

    Each item in the returned list is a dict with keys:
        - title        (str): the article headline
        - description  (str): the article summary
        - source       (str): name of the news source
        - published_at (str): publication timestamp
        - url          (str): link to the full article

    Raises:
        NewsAPIError: On any NewsAPI error (auth, rate-limit, server error).
    """
    params = {
        "q": keyword,
        "pageSize": count,
        "apiKey": NEWS_API_KEY,
        "language": "en",
        "sortBy": "publishedAt",
    }

    logger.info(
        "Fetching up to %d articles for keyword '%s' …", count, keyword
    )

    try:
        response = requests.get(NEWSAPI_BASE_URL, params=params, timeout=15)
    except requests.exceptions.ConnectionError:
        logger.error("Could not connect to NewsAPI.")
        raise NewsAPIError(503, "Could not connect to NewsAPI. Check your internet connection.")
    except requests.exceptions.Timeout:
        logger.error("NewsAPI request timed out.")
        raise NewsAPIError(504, "NewsAPI request timed out. Please try again.")
    except requests.exceptions.RequestException as exc:
        logger.error("Unexpected request error: %s", exc)
        raise NewsAPIError(500, f"An unexpected error occurred: {exc}")

    # Handle HTTP error responses
    if response.status_code == 401:
        logger.error("NewsAPI authentication failed (401).")
        raise NewsAPIError(401, "Invalid API key. Get a free key at https://newsapi.org/register")
    elif response.status_code == 429:
        logger.error("NewsAPI rate limit exceeded (429).")
        raise NewsAPIError(429, "Rate limit exceeded. Free tier allows 100 requests/day.")
    elif response.status_code >= 500:
        logger.error("NewsAPI server error (%d).", response.status_code)
        raise NewsAPIError(503, "NewsAPI is currently unavailable. Please try again later.")
    elif response.status_code != 200:
        body = response.json()
        msg = body.get("message", "Unknown error")
        logger.error("NewsAPI error (%d): %s", response.status_code, msg)
        raise NewsAPIError(response.status_code, msg)

    # Parse successful response
    data = response.json()
    raw_articles = data.get("articles", [])

    articles: list[dict] = []
    for article in raw_articles:
        articles.append(
            {
                "title": article.get("title", ""),
                "description": article.get("description") or "",
                "source": article.get("source", {}).get("name", "Unknown"),
                "published_at": article.get("publishedAt", ""),
                "url": article.get("url", ""),
            }
        )

    logger.info("Fetched %d articles.", len(articles))
    return articles
