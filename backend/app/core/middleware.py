import logging
import uuid

from fastapi import Request


logger = logging.getLogger("aegisops")


async def request_logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())

    request.state.request_id = request_id

    logger.info(
        "Incoming request",
        extra={
            "event": "request_started",
            "request_id": request_id,
        },
    )

    try:
        response = await call_next(request)

        logger.info(
            "Request completed",
            extra={
                "event": "request_completed",
                "request_id": request_id,
            },
        )

        response.headers["X-Request-ID"] = request_id

        return response

    except Exception:
        logger.exception(
            "Request failed",
            extra={
                "event": "request_failed",
                "request_id": request_id,
            },
        )
        raise