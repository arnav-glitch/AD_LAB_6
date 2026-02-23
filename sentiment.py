"""
sentiment.py — Sentiment analysis using TextBlob.
"""

import logging
from textblob import TextBlob

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Polarity-to-category thresholds
# ---------------------------------------------------------------------------
#   polarity > 0.0  →  Positive
#   polarity == 0.0 →  Neutral
#   polarity < 0.0  →  Negative
# ---------------------------------------------------------------------------


def analyze_sentiment(text: str) -> str:
    """
    Compute the sentiment polarity of *text* using TextBlob and return a
    human-readable category: ``"Positive"``, ``"Negative"``, or
    ``"Neutral"``.
    """
    polarity: float = TextBlob(text).sentiment.polarity

    if polarity > 0.0:
        return "Positive"
    elif polarity < 0.0:
        return "Negative"
    else:
        return "Neutral"


def analyze_articles(articles: list[dict]) -> list[dict]:
    """
    Enrich each article dict with a ``sentiment`` field and return the
    updated list.

    Parameters
    ----------
    articles : list[dict]
        Each dict is expected to have ``"title"`` and ``"description"`` keys.

    Returns
    -------
    list[dict]
        The same list of dicts, each now containing an additional
        ``"sentiment"`` key whose value is one of
        ``"Positive"``, ``"Negative"``, or ``"Neutral"``.
    """
    for article in articles:
        combined_text = f"{article.get('title', '')} {article.get('description', '')}".strip()
        article["sentiment"] = analyze_sentiment(combined_text)
        logger.debug(
            "Article from %s → %s",
            article.get("source", "?"),
            article["sentiment"],
        )

    logger.info(
        "Analyzed %d articles — Positive: %d, Negative: %d, Neutral: %d",
        len(articles),
        sum(1 for a in articles if a["sentiment"] == "Positive"),
        sum(1 for a in articles if a["sentiment"] == "Negative"),
        sum(1 for a in articles if a["sentiment"] == "Neutral"),
    )

    return articles

