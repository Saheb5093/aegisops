import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import AegisOpsException
from app.schemas.error import ErrorResponse


logger = logging.getLogger("aegisops")


async def aegisops_exception_handler(
    request: Request,
    exc: AegisOpsException,
) -> JSONResponse:
    request_id = getattr(request.state, "request_id", "unknown")

    logger.warning(
        exc.message,
        extra={
            "event": "application_error",
            "request_id": request_id,
            "error_code": exc.code,
        },
    )

    response = ErrorResponse(
        error={
            "code": exc.code,
            "message": exc.message,
            "request_id": request_id,
        }
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=response.model_dump(),
    )


async def unexpected_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    request_id = getattr(request.state, "request_id", "unknown")

    logger.exception(
        "Unexpected application error",
        extra={
            "event": "unexpected_error",
            "request_id": request_id,
        },
    )

    response = ErrorResponse(
        error={
            "code": "INTERNAL_SERVER_ERROR",
            "message": "An unexpected error occurred.",
            "request_id": request_id,
        }
    )

    return JSONResponse(
        status_code=500,
        content=response.model_dump(),
    )