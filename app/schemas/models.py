"""Pydantic models that define what the API accepts and returns."""
from pydantic import BaseModel, ConfigDict, Field

from app.config.constants import QUESTION_MAX_LENGTH, QUESTION_MIN_LENGTH


class HealthResponse(BaseModel):
    """What GET /health returns."""

    status: str
    app_name: str
    version: str
    environment: str


class Product(BaseModel):
    """One Philips patient monitoring product."""

    code: str
    name: str
    category: str


class ProductListResponse(BaseModel):
    """What GET /products returns."""

    count: int
    products: list[Product]


class QueryRequest(BaseModel):
    """What POST /query expects in the request body."""

    # removes extra spaces, so "   " counts as empty and gets rejected
    model_config = ConfigDict(str_strip_whitespace=True)

    question: str = Field(min_length=QUESTION_MIN_LENGTH, max_length=QUESTION_MAX_LENGTH)


class QueryResponse(BaseModel):
    """What POST /query returns."""

    question: str
    answer: str
    matched_products: list[str]

    

"devices"
class DeviceSummary(BaseModel):
    """Short device details, used in the device list."""

    device_id: str
    serial_number: str | None = None
    model_name: str | None = None
    hospital_name: str | None = None
    device_status: str | None = None


class DeviceDetail(DeviceSummary):
    """Full details of one device."""

    product_family: str | None = None
    device_category: str | None = None
    department_name: str | None = None
    installation_date: str | None = None
    warranty_expiry: str | None = None
    acquisition_cost_usd: float | None = None


class DeviceListResponse(BaseModel):
    """What GET /devices returns."""

    count: int
    devices: list[DeviceSummary]


class HospitalDeviceCount(BaseModel):
    """Number of devices of one model in one hospital."""

    hospital_name: str
    device_count: int


class ModelCountResponse(BaseModel):
    """What GET /devices/model-count returns."""

    model_name: str
    total_devices: int
    hospitals: list[HospitalDeviceCount]


"tickets"
class TicketCount(BaseModel):
    """Number of tickets for one status or one priority."""

    label: str
    ticket_count: int


class TicketSummaryResponse(BaseModel):
    """What GET /tickets/summary returns."""

    total_tickets: int
    by_status: list[TicketCount]
    by_priority: list[TicketCount]


class DepartmentTicketCount(BaseModel):
    """Number of tickets raised by devices in one department."""

    department_name: str
    ticket_count: int


class DepartmentTicketsResponse(BaseModel):
    """What GET /tickets/by-department returns."""

    model_name: str
    departments: list[DepartmentTicketCount]


"maintenance"
class MaintenanceRecord(BaseModel):
    """One maintenance record of a device."""

    maintenance_id: str
    maintenance_type: str | None = None
    scheduled_date: str | None = None
    performed_at: str | None = None
    next_due_date: str | None = None
    maintenance_status: str | None = None
    outcome: str | None = None
    maintenance_cost_usd: float | None = None


class MaintenanceHistoryResponse(BaseModel):
    """What GET /maintenance/{device_id} returns."""

    device_id: str
    count: int
    records: list[MaintenanceRecord]


" document search "
class ChunkResult(BaseModel):
    """One piece of text from a Philips PDF."""

    chunk_id: str
    document_title: str
    page: int
    text: str
    score: int


class SearchResponse(BaseModel):
    """What GET /search returns."""

    keyword: str
    keywords_used: list[str]
    count: int
    results: list[ChunkResult]