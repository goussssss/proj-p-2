"""GET /maintenance/{device_id} endpoint."""
from fastapi import APIRouter, Depends

from app.schemas.models import MaintenanceHistoryResponse
from app.services.fleet_service import FleetService, get_fleet_service

router = APIRouter()


@router.get("/maintenance/{device_id}", response_model=MaintenanceHistoryResponse)
def maintenance_history(
    device_id: str,
    service: FleetService = Depends(get_fleet_service),
) -> MaintenanceHistoryResponse:
    """Return the maintenance history of one device."""
    return service.get_maintenance_history(device_id)