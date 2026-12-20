"""POST /query and GET /search endpoints."""
from fastapi import APIRouter, Depends, Query

from app.config.constants import SEARCH_KEYWORD_MAX_LENGTH, SEARCH_KEYWORD_MIN_LENGTH
from app.schemas.models import QueryRequest, QueryResponse, SearchResponse
from app.services.assistant_service import AssistantService, get_assistant_service
from app.services.document_service import DocumentService, get_document_service

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def answer_question(
    payload: QueryRequest,
    service: AssistantService = Depends(get_assistant_service),
) -> QueryResponse:
    """Answer the user's question."""
    return service.answer_query(payload.question)


@router.get("/search", response_model=SearchResponse)
def search_documents(
    keyword: str = Query(
        min_length=SEARCH_KEYWORD_MIN_LENGTH, max_length=SEARCH_KEYWORD_MAX_LENGTH
    ),
    service: DocumentService = Depends(get_document_service),
) -> SearchResponse:
    """Find the Philips PDF chunks that contain a keyword."""
    return service.search(keyword)