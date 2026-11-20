
import asyncio
from functools import lru_cache

from google import genai

from app.core.config import get_settings


@lru_cache(maxsize=1)
def get_gemini_client() -> genai.Client:
    """
    Create and cache the Gemini API client.
    """

    settings = get_settings()

    if not settings.GEMINI_API_KEY:
        raise ValueError("Gemini API key is not configured.")

    return genai.Client(api_key=settings.GEMINI_API_KEY)


async def generate_response(prompt: str) -> str:
    """
    Generate an AI response using Google's Gemini Interactions API.
    """

    settings = get_settings()
    client = get_gemini_client()

    interaction = await asyncio.to_thread(
        client.interactions.create,
        model=settings.GEMINI_MODEL,
        input=prompt,
    )

    response = interaction.output_text

    if not response:
        raise RuntimeError("Gemini returned an empty response.")

    return response
