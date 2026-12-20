"""Read-only database queries for devices, tickets and maintenance.
The SQL itself lives in the sql/ folder, one file per query."""
from functools import lru_cache

from fastapi import Depends, HTTPException
from psycopg2.extras import RealDictCursor

from app.config.constants import DEVICE_NOT_FOUND_MESSAGE, SQL_DIR, TOP_DEPARTMENTS_LIMIT
from app.config.logg_config import get_logger
from app.dependencies.database import get_db_connection
from app.schemas.models import (
    DepartmentTicketCount,
    DepartmentTicketsResponse,
    DeviceDetail,
    DeviceListResponse,
    DeviceSummary,
    HospitalDeviceCount,
    MaintenanceHistoryResponse,
    MaintenanceRecord,
    ModelCountResponse,
    TicketCount,
    TicketSummaryResponse,
)

logger = get_logger(__name__)


@lru_cache
def load_sql(file_name: str) -> str:
    """Read one .sql file from the sql folder."""
    return (SQL_DIR / file_name).read_text(encoding="utf-8")


class FleetService:
    """Runs the SELECT queries and turns the rows into response models."""

    def __init__(self, connection) -> None:
        self.connection = connection

    def _fetch_all(self, sql_file: str, params: tuple = ()) -> list[dict]:
        """Run a query and return all rows as dictionaries."""
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(load_sql(sql_file), params)
            return cursor.fetchall()

    def _check_device_exists(self, device_id: str) -> None:
        """Raise a 404 if there is no device with this id."""
        if not self._fetch_all("device_exists.sql", (device_id,)):
            raise HTTPException(status_code=404, detail=DEVICE_NOT_FOUND_MESSAGE)

    def list_devices(self, limit: int) -> DeviceListResponse:
        """Return the first devices, sorted by serial number."""
        rows = self._fetch_all("devices_list.sql", (limit,))
        devices = [DeviceSummary(**row) for row in rows]
        logger.info("Listed %d device(s)", len(devices))
        return DeviceListResponse(count=len(devices), devices=devices)

    def get_device(self, device_id: str) -> DeviceDetail:
        """Return one device with its model, hospital and department."""
        rows = self._fetch_all("device_by_id.sql", (device_id,))
        if not rows:
            raise HTTPException(status_code=404, detail=DEVICE_NOT_FOUND_MESSAGE)
        return DeviceDetail(**rows[0])

    def count_model_by_hospital(self, model_name: str) -> ModelCountResponse:
        """How many devices of a model each hospital has."""
        rows = self._fetch_all("model_count_by_hospital.sql", (model_name,))
        hospitals = [HospitalDeviceCount(**row) for row in rows]
        total = sum(item.device_count for item in hospitals)
        return ModelCountResponse(model_name=model_name, total_devices=total, hospitals=hospitals)

    def get_ticket_summary(self) -> TicketSummaryResponse:
        """Ticket counts by status and by priority."""
        by_status = [TicketCount(**row) for row in self._fetch_all("tickets_by_status.sql")]
        by_priority = [TicketCount(**row) for row in self._fetch_all("tickets_by_priority.sql")]
        total = sum(item.ticket_count for item in by_status)
        return TicketSummaryResponse(
            total_tickets=total, by_status=by_status, by_priority=by_priority
        )

    def get_tickets_by_department(self, model_name: str) -> DepartmentTicketsResponse:
        """Departments with the most tickets for one model."""
        rows = self._fetch_all("tickets_by_department.sql", (model_name, TOP_DEPARTMENTS_LIMIT))
        departments = [DepartmentTicketCount(**row) for row in rows]
        return DepartmentTicketsResponse(model_name=model_name, departments=departments)

    def get_maintenance_history(self, device_id: str) -> MaintenanceHistoryResponse:
        """All maintenance records of one device, newest first."""
        self._check_device_exists(device_id)
        rows = self._fetch_all("maintenance_by_device.sql", (device_id,))
        records = [MaintenanceRecord(**row) for row in rows]
        return MaintenanceHistoryResponse(device_id=device_id, count=len(records), records=records)


def get_fleet_service(connection=Depends(get_db_connection)) -> FleetService:
    """FastAPI calls this and passes the service into the endpoints."""
    return FleetService(connection)