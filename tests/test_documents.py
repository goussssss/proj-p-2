"""Tests for the keyword search over document chunks (no database needed)."""
import json

import pytest
from fastapi import HTTPException

from app.services.document_service import DocumentService, get_keywords

SAMPLE_CHUNKS = [
    {"chunk_id": "DOC-01-p1-1", "document_title": "MX40 IFU", "page": 1,
     "text": "Replace the Battery when the low battery alarm sounds."},
    {"chunk_id": "DOC-01-p2-1", "document_title": "MX40 IFU", "page": 2,
     "text": "Clean the device with a soft cloth."},
    {"chunk_id": "DOC-01-p3-1", "document_title": "MX40 IFU", "page": 3,
     "text": "A dying battery will make the alarm sound."},
]


def make_service(tmp_path):
    """Write the sample chunks to a temporary file and point the service at it."""
    chunks_file = tmp_path / "chunks.json"
    chunks_file.write_text(json.dumps(SAMPLE_CHUNKS), encoding="utf-8")
    return DocumentService(chunks_path=chunks_file)


def test_get_keywords_drops_filler_words():
    assert get_keywords("What does the manual say about battery?") == ["battery"]


def test_search_single_word_ignores_case(tmp_path):
    result = make_service(tmp_path).search("BATTERY")
    assert result.count == 2
    assert result.keywords_used == ["battery"]


def test_search_sentence_uses_the_meaningful_words(tmp_path):
    result = make_service(tmp_path).search("battery is dying")
    assert result.keywords_used == ["battery", "dying"]
    assert result.results[0].chunk_id == "DOC-01-p3-1"


def test_search_puts_best_match_first(tmp_path):
    result = make_service(tmp_path).search("dying battery alarm")
    assert result.results[0].chunk_id == "DOC-01-p3-1"
    assert result.results[0].score == 3
    assert result.results[1].score == 2


def test_search_with_no_match_returns_empty_list(tmp_path):
    result = make_service(tmp_path).search("wireless")
    assert result.count == 0
    assert result.results == []


def test_search_with_only_filler_words_returns_empty_list(tmp_path):
    result = make_service(tmp_path).search("what is the")
    assert result.keywords_used == []
    assert result.count == 0


def test_search_without_chunk_file_returns_404(tmp_path):
    service = DocumentService(chunks_path=tmp_path / "missing.json")
    with pytest.raises(HTTPException) as error:
        service.search("battery")
    assert error.value.status_code == 404