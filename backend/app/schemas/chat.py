from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="Message sent by the user"
    )


class ChatResponse(BaseModel):
    response: str = Field(
        ...,
        description="AI-generated response"
    )
    model: str