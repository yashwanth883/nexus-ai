from contextlib import asynccontextmanager
from typing import AsyncGenerator
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from app.core.config import get_settings
from app.api.router import api_router

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Lifespan context manager for startup and shutdown events.
    Clean place to initialize clients (e.g., Gemini SDK, database pools)
    and clean up resources on shutdown.
    """
    # Startup logic
    print(f"Starting {settings.PROJECT_NAME} in [{settings.APP_ENV}] mode...")
    yield
    # Shutdown logic
    print(f"Shutting down {settings.PROJECT_NAME}...")


def create_application() -> FastAPI:
    """
    Application factory creating and configuring the FastAPI instance.
    """
    application = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan,
    )

    # Configure Cross-Origin Resource Sharing (CORS)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins if settings.cors_origins else ["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include modular API routers under the API_V1 prefix
    application.include_router(api_router, prefix=settings.API_V1_STR)

    @application.get("/", tags=["Root"])
    async def root():
        """Root endpoint returning service identity and documentation pointers."""
        return {
            "name": settings.PROJECT_NAME,
            "version": settings.VERSION,
            "status": "online",
            "docs_url": "/docs",
            "health_url": f"{settings.API_V1_STR}/health",
        }

    @application.get("/health", tags=["Health"], include_in_schema=False)
    async def liveness():
        """Top-level health check endpoint often targeted by AWS ALB / container orchestrators."""
        return {"status": "healthy"}

    return application


app = create_application()

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )

