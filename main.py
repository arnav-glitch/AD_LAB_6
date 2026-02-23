"""
main.py — FastAPI application and endpoints.
"""

import logging
import pathlib

from fastapi import FastAPI, HTTPException, Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from news_client import fetch_news, NewsAPIError
from sentiment import analyze_articles

# ---------------------------------------------------------------------------
# Logging setup  (Task 20)
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# FastAPI app  (Task 14)
# ---------------------------------------------------------------------------
app = FastAPI(
    title="Sentiment Prediction API",
    description=(
        "Fetch news articles from NewsAPI by keyword and analyse "
        "their sentiment using TextBlob.  Each article is categorised as "
        "**Positive**, **Negative**, or **Neutral**."
    ),
    version="1.0.0",
)

# ---------------------------------------------------------------------------
# Templates
# ---------------------------------------------------------------------------
BASE_DIR = pathlib.Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# ---------------------------------------------------------------------------
# Pydantic models  (Tasks 15 & 16)
# ---------------------------------------------------------------------------


class NewsRequest(BaseModel):
    """Request body for the /fetch_news/ endpoint."""

    keyword: str = Field(..., min_length=1, description="Search keyword")
    count: int = Field(
        default=10, ge=1, le=100, description="Number of articles to fetch"
    )


class ArticleResult(BaseModel):
    """A single news article with its sentiment."""

    title: str
    description: str
    source: str
    published_at: str
    url: str
    sentiment: str


class NewsResponse(BaseModel):
    """Response body for the /fetch_news/ endpoint."""

    keyword: str
    count: int
    articles: list[ArticleResult]


# ---------------------------------------------------------------------------
# Endpoints  (Tasks 17 & 18)
# ---------------------------------------------------------------------------


@app.get("/", tags=["General"])
async def root():
    """Return a welcome / health-check message."""
    logger.info("Root endpoint hit.")
    return {
        "message": "Welcome to the Sentiment Prediction API!",
        "docs": "/docs",
        "ui": "/ui",
        "status": "running",
    }


@app.get("/ui", tags=["General"], include_in_schema=False)
async def ui(request: Request):
    """Serve the interactive web UI."""
    logger.info("UI endpoint hit.")
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/fetch_news/", response_model=NewsResponse, tags=["News"])
async def fetch_and_analyse_news(request: NewsRequest):
    """
    Fetch news articles matching **keyword**, run sentiment analysis, and
    return the enriched results.
    """
    logger.info(
        "POST /fetch_news/ — keyword=%r, count=%d",
        request.keyword,
        request.count,
    )

    # ------------------------------------------------------------------
    # Error handling  (Task 19)
    # ------------------------------------------------------------------
    try:
        articles = fetch_news(keyword=request.keyword, count=request.count)
    except NewsAPIError as exc:
        logger.error("NewsAPI error [%d]: %s", exc.status_code, exc.message)
        raise HTTPException(
            status_code=exc.status_code,
            detail=exc.message,
        )
    except Exception as exc:
        logger.error("Unexpected error: %s", exc)
        raise HTTPException(
            status_code=500,
            detail=f"An unexpected error occurred: {exc}",
        )

    # Sentiment analysis
    analysed = analyze_articles(articles)

    logger.info("Returning %d analysed articles.", len(analysed))
    return NewsResponse(
        keyword=request.keyword,
        count=len(analysed),
        articles=analysed,
    )
