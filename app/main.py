"""Starting point of the app."""
from fastapi import FastAPI

from app.config.logg_config import setup_logging
from app.config.settings import get_settings
from app.errors import register_exception_handlers
from app.router import devices, health, maintenance, products, query, tickets

settings = get_settings()
setup_logging(settings.log_level)

app = FastAPI(title=settings.app_name, version=settings.app_version)
register_exception_handlers(app)

app.include_router(health.router)
app.include_router(products.router)
app.include_router(query.router)
app.include_router(devices.router)
app.include_router(tickets.router)
app.include_router(maintenance.router)