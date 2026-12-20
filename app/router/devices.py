"""Device endpoints: GET /devices, GET /devices/model-count, GET /devices/{device_id}."""
from fastapi import APIRouter, Depends, Query

from app.config.constants import (
    DEVICE_LIST_DEFAULT,
    DEVICE_LIST_MAX,
    MODEL_NAME_MAX_LENGTH,
    MODEL_NAME_MIN_LENGTH,
)
from app.schemas.models import DeviceDetail, DeviceListResponse, ModelCountResponse
from app.services.fleet_service import FleetService, get_fleet_service

router = APIRouter()


@router.get("/devices", response_model=DeviceListResponse)
def list_devices(
    limit: int = Query(DEVICE_LIST_DEFAULT, ge=1, le=DEVICE_LIST_MAX),
    service: FleetService = Depends(get_fleet_service),
) -> DeviceListResponse:
    """Return a list of devices."""
    return service.list_devices(limit)


# This must stay above /devices/{device_id}, or "model-count" would be read as a device id
@router.get("/devices/model-count", response_model=ModelCountResponse)
def model_count(
    model_name: str = Query(min_length=MODEL_NAME_MIN_LENGTH, max_length=MODEL_NAME_MAX_LENGTH),
    service: FleetService = Depends(get_fleet_service),
) -> ModelCountResponse:
    """How many devices of a model are installed in each hospital."""
    return service.count_model_by_hospital(model_name)


@router.get("/devices/{device_id}", response_model=DeviceDetail)
def get_device(
    device_id: str,
    service: FleetService = Depends(get_fleet_service),
) -> DeviceDetail:
    """Return the details of one device."""
    return service.get_device(device_id)