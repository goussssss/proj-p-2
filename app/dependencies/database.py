"""Opens a read-only connection to PostgreSQL for each request."""
from collections.abc import Iterator

import psycopg2
from fastapi import Depends, HTTPException

from app.config.constants import DATABASE_UNAVAILABLE_MESSAGE
from app.config.logg_config import get_logger
from app.config.settings import Settings, get_settings

logger = get_logger(__name__)


def get_db_connection(settings: Settings = Depends(get_settings)) -> Iterator:
    """Connect to the database, give the connection to the endpoint, then close it."""
    try:
        connection = psycopg2.connect(
            host=settings.db_host,
            port=settings.db_port,
            dbname=settings.db_name,
            user=settings.db_user,
            password=settings.db_password,
            connect_timeout=5,
        )
    except psycopg2.OperationalError as error:
        logger.error("Could not connect to the database: %s", error)
        raise HTTPException(status_code=503, detail=DATABASE_UNAVAILABLE_MESSAGE) from error

    # read-only, so no query can change the data
    connection.set_session(readonly=True)
    try:
        yield connection
    finally:
        connection.close()