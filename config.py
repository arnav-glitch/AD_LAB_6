"""
config.py — Load API credentials from environment variables / .env file.
"""

import os
from dotenv import load_dotenv

# Load variables from .env into the environment
load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
