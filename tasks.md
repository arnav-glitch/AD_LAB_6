# Tasks — Sentiment Prediction API

---

## Phase 1: Project Setup & Dependencies

- [x] 1. Create a Python virtual environment (`python -m venv venv`) and activate it
- [x] 2. Install required packages: `fastapi`, `uvicorn`, `requests`, `textblob`, `scikit-learn`, `pandas`, `python-dotenv`
- [x] 3. Download TextBlob corpora (`python -m textblob.download_corpora`)
- [x] 4. Create the project file skeleton: `main.py`, `news_client.py`, `sentiment.py`, `config.py`
- [x] 5. Generate a frozen `requirements.txt` from the virtual environment

---

## Phase 2: NewsAPI Authentication & Article Fetching (`news_client.py`)

- [x] 6. Update `.env` file with a single `NEWS_API_KEY` placeholder (remove old Twitter keys)
- [x] 7. Update `config.py` to load `NEWS_API_KEY` instead of the 4 Twitter credentials
- [x] 8. Create `news_client.py` with `fetch_news(keyword, count)` — call NewsAPI `/v2/everything` endpoint and return a list of dicts with `title`, `description`, `source`, `published_at`, and `url` fields
- [x] 9. Add error handling for 401 (invalid key), 429 (rate limit), and 5xx (server error) responses
- [x] 10. Delete the old `twitter_client.py`

---

## Phase 3: Sentiment Analysis Module (`sentiment.py`)

- [x] 11. Define polarity-to-category thresholds (Positive > 0.0, Neutral = 0.0, Negative < 0.0)
- [x] 12. Implement `analyze_sentiment(text) → str` using `TextBlob(text).sentiment.polarity` mapped to the defined categories
- [x] 13. Rename `analyze_tweets()` → `analyze_articles()` — analyze sentiment on `title + description` and enrich each article dict with a `sentiment` field

---

## Phase 4: FastAPI Application (`main.py`)

- [x] 14. Update the FastAPI app title and description to reference news articles
- [x] 15. Rename Pydantic request model to `NewsRequest` with `keyword: str` and `count: int` (default 10)
- [x] 16. Rename Pydantic response models to `ArticleResult` and `NewsResponse`
- [x] 17. Update root endpoint `GET /` welcome message
- [x] 18. Rename endpoint to `POST /fetch_news/` — call `fetch_news`, run `analyze_articles`, and return results
- [x] 19. Update error handling for `requests.exceptions` instead of `tweepy` exceptions
- [x] 20. Update logging to track API calls and errors

---

## Phase 5: Run & Test

- [x] 21. Install `requests` package and re-freeze `requirements.txt` (remove `tweepy`)
- [x] 22. Start the server with `uvicorn main:app --reload`
- [x] 23. Test the root endpoint (`GET /`) and verify the welcome message
- [x] 24. Test the news endpoint (`POST /fetch_news/`) with a sample keyword and count
- [x] 25. Verify each returned article includes a `sentiment` field with value Positive, Negative, or Neutral
- [x] 26. Test via the auto-generated Swagger UI at `/docs`

---

## Phase 6: Final Checks & Cleanup

- [x] 27. Ensure `.env` is listed in `.gitignore`
- [x] 28. Verify the project structure matches the plan (`config.py`, `news_client.py`, `sentiment.py`, `main.py`, `requirements.txt`, `.env`)
- [x] 29. Review code for modularity — confirm news client, sentiment logic, and FastAPI app are in separate files
- [x] 30. Confirm all Pydantic models are used for request and response schemas
