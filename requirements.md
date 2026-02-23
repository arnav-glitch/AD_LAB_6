# Experiment 6: Sentiment Prediction API Using FastAPI and X (formerly Twitter) Tweets

## Objective

Create a sentiment prediction API using FastAPI, which analyzes Twitter tweets for positive, negative, or neutral sentiment. This lab integrates natural language processing (NLP) techniques with a lightweight and high-performance API framework.

---

## Requirements

### Step 1: Set Up the Environment

1. Install the required Python libraries: **FastAPI**, **Tweepy**, **TextBlob**, **scikit-learn**, **pandas**, and **uvicorn**.
2. Create a X (Twitter) Developer account.
3. Create a new application to obtain API keys.

### Step 2: Tweet Fetching

4. Use the **Tweepy** library to authenticate with the Twitter API.
5. Write a function to search for tweets containing a specific keyword or hashtag.
6. Fetch a specified number of recent tweets and return their text and metadata.

### Step 3: Sentiment Analysis

7. Use **TextBlob** or a similar NLP library to perform sentiment analysis on tweet text.
8. Define categories for sentiment (e.g., **Positive**, **Negative**, **Neutral**) based on the polarity score.
9. Create a function that takes text as input and returns the sentiment category.

### Step 4: FastAPI Application

10. Initialize a **FastAPI** application.
11. Define endpoints:
    1. A **root endpoint** (e.g., `/`) to confirm the API is running.
    2. A **POST endpoint** (e.g., `/fetch_tweets/`) to accept user inputs such as keyword and number of tweets to fetch.
12. Ensure the `/fetch_tweets/` endpoint integrates the tweet-fetching and sentiment analysis functions.

### Step 5: Run and Test the API

13. Run the API using **uvicorn** in development mode (`--reload` flag for auto-updates).
14. Use a tool like **Postman**, **CURL**, or a web browser to test:
    1. The root endpoint for a welcome message.
    2. The POST endpoint by providing a sample keyword and tweet count in the request payload.
15. Verify the output includes fetched tweets with their respective sentiment analysis.
