"""Fixed values used across the app. These only change when the code changes."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

QUESTION_MIN_LENGTH = 3
QUESTION_MAX_LENGTH = 500

HEALTH_STATUS_OK = "ok"

INVALID_REQUEST_MESSAGE = "Invalid request"
INTERNAL_ERROR_MESSAGE = "Internal server error"
NO_PRODUCT_FOUND_MESSAGE = "No supported product found in your question. Try mentioning one, like P1."
DATABASE_UNAVAILABLE_MESSAGE = "Could not connect to the database. Check that PostgreSQL is running and the .env values are correct."
DEVICE_NOT_FOUND_MESSAGE = "Device not found"
CHUNKS_NOT_FOUND_MESSAGE = "No document chunks found. Run: python -m scripts.process_pdfs"

# Week 2: database queries
SQL_DIR = BASE_DIR / "sql"
DEVICE_LIST_DEFAULT = 20
DEVICE_LIST_MAX = 100
MODEL_NAME_MIN_LENGTH = 2
MODEL_NAME_MAX_LENGTH = 100
TOP_DEPARTMENTS_LIMIT = 10

# Week 2: documents
PRODUCTS_CSV_PATH = BASE_DIR / "data" / "products.csv"
PDF_LINKS_CSV_PATH = BASE_DIR / "data" / "pdf_links.csv"
PDF_DIR = BASE_DIR / "data" / "pdfs"
CHUNKS_PATH = BASE_DIR / "data" / "chunks" / "chunks.json"
PDF_PRIORITY_TO_USE = "Essential"
CHUNK_SIZE = 1000
SEARCH_KEYWORD_MIN_LENGTH = 3
SEARCH_KEYWORD_MAX_LENGTH = 100
SEARCH_MAX_RESULTS = 10

STOP_WORDS = {
    "a", "an", "and", "are", "about", "as", "at", "be", "by", "can", "do", "does",
    "for", "from", "how", "i", "in", "is", "it", "its", "manual", "me", "my", "of",
    "on", "or", "say", "says", "so", "tell", "that", "the", "this", "to", "was",
    "what", "when", "where", "which", "who", "why", "will", "with",
}