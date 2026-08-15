import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.exception_handlers import (
    aegisops_exception_handler,
    unexpected_exception_handler,
)
from app.core.exceptions import AegisOpsException
from app.core.logging import configure_logging
from app.core.middleware import request_logging_middleware


configure_logging()

logger = logging.getLogger("aegisops")

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(
        "Application started",
        extra={
            "event": "application_startup",
        },
    )

    yield

    logger.info(
        "Application shutting down",
        extra={
            "event": "application_shutdown",
        },
    )


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Intelligent Cloud Operations & Self-Healing Platform",
    lifespan=lifespan,
)

app.middleware("http")(request_logging_middleware)

app.add_exception_handler(
    AegisOpsException,
    aegisops_exception_handler,
)

app.add_exception_handler(
    Exception,
    unexpected_exception_handler,
)

app.include_router(api_router)