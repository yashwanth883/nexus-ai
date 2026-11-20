from fastapi import APIRouter, Depends
from app.core.config import Settings, get_settings
from app.schemas.health import HealthCheckResponse

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthCheckResponse,
    summary="Health check endpoint",
    description="Returns the operational status, version, and environment of the Nexus AI API.",
)
async def health_check(
    settings: Settings = Depends(get_settings),
) -> HealthCheckResponse:
    """
    Health check handler. Useful for monitoring uptime,
    Docker container health probes, and AWS ALB / ECS health checks.
    """
    return HealthCheckResponse(
        status="healthy",
        app_name=settings.PROJECT_NAME,
        environment=settings.APP_ENV,
        version=settings.VERSION,
    )

