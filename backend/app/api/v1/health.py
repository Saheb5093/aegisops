from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.health import HealthResponse
from app.services.health_service import HealthService


router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get(
    "",
    response_model=HealthResponse,
    summary="Application health check",
)
def health_check() -> HealthResponse:
    settings = get_settings()
    service = HealthService(settings)

    return service.get_health()