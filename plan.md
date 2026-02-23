# Development Plan — Sentiment Prediction API

## Overview

Build a FastAPI-based REST API that fetches news articles from [NewsAPI](https://newsapi.org) using a given keyword, performs sentiment analysis on each article using TextBlob, and returns results categorized as **Positive**, **Negative**, or **Neutral**. The final deliverable is a single runnable Python application with clearly defined endpoints.

---

## Phases

### Phase 1: Project Setup & Dependencies

| Task | Details |
|------|---------|
| Create virtual environment | `python -m venv venv` and activate it |
| Install packages | `pip install fastapi uvicorn requests textblob scikit-learn pandas python-dotenv` |
| Download TextBlob corpora | `python -m textblob.download_corpora` |
| Create project files | `main.py`, `news_client.py`, `sentiment.py`, `config.py`, `requirements.txt` |

**Deliverable:** A clean project skeleton with all dependencies installed and a frozen `requirements.txt`.

---

### Phase 2: NewsAPI Authentication & Article Fetching (`news_client.py`)

1. **Store credentials securely** — Use environment variables (or a `.env` file with `python-dotenv`) for `NEWS_API_KEY`.
2. **Implement `fetch_news(keyword, count)`** — Use `requests.get()` to call `https://newsapi.org/v2/everything` with the keyword. Return a list of dicts containing at minimum:
   - `title` — the article headline
   - `description` — the article summary
   - `source` — name of the news source
   - `published_at` — publication timestamp
   - `url` — link to the full article
3. **Error handling** — Handle 401 (invalid key), 429 (rate limit), and 5xx (server error) responses with clear error messages.

---

### Phase 3: Sentiment Analysis Module (`sentiment.py`)

1. **Define polarity thresholds:**
   | Polarity Range | Category |
   |----------------|----------|
   | > 0.0 | Positive |
   | = 0.0 | Neutral |
   | < 0.0 | Negative |

2. **Implement `analyze_sentiment(text) → str`** — Use `TextBlob(text).sentiment.polarity` and map to the categories above.

3. **Implement `analyze_articles(articles) → list`** — Accept the list from Phase 2, compute sentiment on `title + description`, attach a `sentiment` field to each article dict, and return the enriched list.

---

### Phase 4: FastAPI Application (`main.py`)

1. **Initialize the app** — `app = FastAPI()` with a title and description.
2. **Define request model** — A Pydantic `BaseModel` with fields:
   - `keyword: str`
   - `count: int` (default = 10)
3. **Root endpoint `GET /`** — Return a welcome/status JSON message.
4. **News endpoint `POST /fetch_news/`** — Accept the request model, call `fetch_news`, run `analyze_articles`, and return the results.
5. **Error handling** — Wrap NewsAPI calls in try/except; return clear HTTP error responses (e.g., 401 for auth failure, 429 for rate limit, 503 for API downtime).

---

### Phase 5: Run & Test

1. **Start the server:**
   ```bash
   uvicorn main:app --reload
   ```
2. **Test root endpoint:**
   ```bash
   curl http://127.0.0.1:8000/
   ```
3. **Test news endpoint:**
   ```bash
   curl -X POST http://127.0.0.1:8000/fetch_news/ \
        -H "Content-Type: application/json" \
        -d '{"keyword": "technology", "count": 5}'
   ```
4. **Verify** that each returned article includes a `sentiment` field with value Positive, Negative, or Neutral.
5. Optionally test via the auto-generated Swagger UI at `http://127.0.0.1:8000/docs`.

---

## Project Structure

```
AD_Lab_6/
├── config.py            # API key / env loading
├── news_client.py       # NewsAPI article fetching
├── sentiment.py         # TextBlob sentiment analysis
├── main.py              # FastAPI app & endpoints
├── requirements.txt     # Frozen pip dependencies
├── .env                 # NewsAPI credentials (git-ignored)
├── requirements.md      # Lab requirements
└── plan.md              # This plan
```

---

## Dependencies & Risks

| Area | Concern | Mitigation |
|------|---------|------------|
| **NewsAPI access** | Free tier limited to 100 requests/day and localhost-only. | More than sufficient for a lab exercise; document the limitation. |
| **NewsAPI key** | Requires free registration at newsapi.org. | Sign up takes < 1 minute; no credit card needed. |
| **TextBlob accuracy** | TextBlob uses a simple pattern-based analyzer — accuracy on headlines may be limited. | Acceptable for a lab exercise; note the limitation. |
| **Credential security** | Hard-coding API keys is a security risk. | Use environment variables / `.env` file; add `.env` to `.gitignore`. |
| **Network dependency** | Tests require live internet and NewsAPI availability. | Consider adding an offline mock/fallback mode for demo purposes. |

---

## Considerations

- **Pydantic models** should be used for both request and response schemas to benefit from FastAPI's automatic validation and Swagger documentation.
- **Logging** should be added to track API calls and errors.
- Keep the code **modular** — separate files for news client, sentiment logic, and the FastAPI app — so each component can be tested and maintained independently.
