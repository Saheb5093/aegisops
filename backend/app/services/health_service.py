import logging
from datetime import datetime, timezone

from app.core.config import Settings
from app.schemas.health import HealthResponse


logger = logging.getLogger("aegisops.health")


class HealthService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def get_health(self) -> HealthResponse:
        logger.info(
            "Health check completed successfully",
            extra={
                "event": "health_check",
            },
        )

        return HealthResponse(
            status="healthy",
            application=self.settings.app_name,
            version=self.settings.app_version,
            environment=self.settings.environment,
            timestamp=datetime.now(timezone.utc),
        )