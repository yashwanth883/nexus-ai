import logging

from fastapi import APIRouter, HTTPException, status

from app.core.config import get_settings
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.gemini import generate_response

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post(
    "/chat",
    response_model=ChatResponse,
    summary="Generate an AI response",
    tags=["Chat"]
)
async def chat(request: ChatRequest) -> ChatResponse:
    try:
        response = await generate_response(request.message)

        return ChatResponse(
            response=response,
            model=get_settings().GEMINI_MODEL
        )

    except ValueError as exc:
        logger.error("Gemini configuration error: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="AI service is not configured."
        ) from exc

    except Exception:
        logger.exception("Gemini request failed")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Unable to generate an AI response. Please try again."
        )