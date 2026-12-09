
import os
from pathlib import Path
from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Website configuration
BASE_URL = "https://books.toscrape.com/"
REQUEST_TIMEOUT = 15

# HTTP headers
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

# Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "database": os.getenv("DB_NAME", "web_scraper_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "")
}

# Export configuration
EXPORT_DIR = BASE_DIR / "exports"
CSV_PATH = EXPORT_DIR / "books_data.csv"
EXCEL_PATH = EXPORT_DIR / "books_data.xlsx"

# Log configuration
LOG_DIR = BASE_DIR / "logs"
LOG_PATH = LOG_DIR / "app.log"
