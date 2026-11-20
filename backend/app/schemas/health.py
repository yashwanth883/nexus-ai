from pydantic import BaseModel, Field


class HealthCheckResponse(BaseModel):
    """
    Schema for system health response.
    """
    status: str = Field(..., description="Service status", examples=["healthy"])
    app_name: str = Field(..., description="Name of the application", examples=["Nexus AI"])
    environment: str = Field(..., description="Running environment", examples=["development"])
    version: str = Field(..., description="Application version", examples=["0.1.0"])

