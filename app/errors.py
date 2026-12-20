"""All error handling lives here, so every error response looks the same."""
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config.constants import INTERNAL_ERROR_MESSAGE, INVALID_REQUEST_MESSAGE
from app.config.logg_config import get_logger

logger = get_logger(__name__)


async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Runs when the request data is wrong, like an empty or missing question."""
    details = []
    for error in exc.errors():
        field = error["loc"][-1]
        message = error["msg"]
        details.append(f"{field}: {message}")

    logger.warning("Bad request on %s", request.url.path)
    return JSONResponse(
        status_code=422,
        content={"error": INVALID_REQUEST_MESSAGE, "details": details},
    )


async def http_error_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """Runs for errors we raise on purpose, like 404 device not found."""
    logger.warning("HTTP %s on %s: %s", exc.status_code, request.url.path, exc.detail)
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})


async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Runs when something breaks that we didn't expect."""
    logger.error("Unexpected error on %s", request.url.path, exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={"error": INTERNAL_ERROR_MESSAGE},
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Tell the app which function handles which error."""
    app.add_exception_handler(RequestValidationError, validation_error_handler)
    app.add_exception_handler(StarletteHTTPException, http_error_handler)
    app.add_exception_handler(Exception, unhandled_error_handler)