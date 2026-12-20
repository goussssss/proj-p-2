"""Ticket endpoints: GET /tickets/summary and GET /tickets/by-department."""
from fastapi import APIRouter, Depends, Query

from app.config.constants import MODEL_NAME_MAX_LENGTH, MODEL_NAME_MIN_LENGTH
from app.schemas.models import DepartmentTicketsResponse, TicketSummaryResponse
from app.services.fleet_service import FleetService, get_fleet_service

router = APIRouter()


@router.get("/tickets/summary", response_model=TicketSummaryResponse)
def ticket_summary(
    service: FleetService = Depends(get_fleet_service),
) -> TicketSummaryResponse:
    """Ticket counts by status and priority."""
    return service.get_ticket_summary()


@router.get("/tickets/by-department", response_model=DepartmentTicketsResponse)
def tickets_by_department(
    model_name: str = Query(min_length=MODEL_NAME_MIN_LENGTH, max_length=MODEL_NAME_MAX_LENGTH),
    service: FleetService = Depends(get_fleet_service),
) -> DepartmentTicketsResponse:
    """Departments with the most service tickets for a model."""
    return service.get_tickets_by_department(model_name)