from fastapi import APIRouter

from app.api.v1.endpoints import health, chat

api_router = APIRouter()

# Register endpoint modules
api_router.include_router(health.router, tags=["Health"])
api_router.include_router(chat.router, tags=["Chat"])