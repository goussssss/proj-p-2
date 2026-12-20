"""Keyword search over the text chunks made from the Philips PDFs."""
import json
import re
from pathlib import Path

from fastapi import HTTPException

from app.config.constants import (
    CHUNKS_NOT_FOUND_MESSAGE,
    CHUNKS_PATH,
    SEARCH_MAX_RESULTS,
    STOP_WORDS,
)
from app.config.logg_config import get_logger
from app.schemas.models import ChunkResult, SearchResponse

logger = get_logger(__name__)


def get_keywords(text: str) -> list[str]:
    """Split a sentence into words and drop filler words like 'is' and 'the'."""
    keywords = []
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        if word not in STOP_WORDS and word not in keywords:
            keywords.append(word)
    return keywords


class DocumentService:
    """Reads the chunk file and finds the chunks that contain the keywords."""

    def __init__(self, chunks_path: Path = CHUNKS_PATH) -> None:
        self.chunks_path = chunks_path

    def _load_chunks(self) -> list[dict]:
        """Read all chunks from the JSON file."""
        if not self.chunks_path.exists():
            raise HTTPException(status_code=404, detail=CHUNKS_NOT_FOUND_MESSAGE)
        with open(self.chunks_path, encoding="utf-8") as file:
            return json.load(file)

    def search(self, keyword: str, max_results: int = SEARCH_MAX_RESULTS) -> SearchResponse:
        """Return the chunks that contain the most of the words in the text.
        The score of a chunk is how many of the words it contains."""
        chunks = self._load_chunks()
        keywords = get_keywords(keyword)

        matches = []
        if keywords:
            for chunk in chunks:
                chunk_text = chunk["text"].lower()
                score = sum(1 for word in keywords if word in chunk_text)
                if score > 0:
                    matches.append((score, chunk))

        # highest score first, chunks with the same score keep their order
        matches.sort(key=lambda match: match[0], reverse=True)
        results = [ChunkResult(**chunk, score=score) for score, chunk in matches[:max_results]]

        logger.info("Search '%s' used %s, found %d chunk(s)", keyword, keywords, len(results))
        return SearchResponse(
            keyword=keyword, keywords_used=keywords, count=len(results), results=results
        )


def get_document_service() -> DocumentService:
    """FastAPI calls this and passes the service into the endpoints."""
    return DocumentService()