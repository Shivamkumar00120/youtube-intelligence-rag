
from pydantic import BaseModel, Field
from typing import Optional


class ChatRequest(BaseModel):

    video_id: str = Field(
        ...,
        min_length=11,
        max_length=11,
        description="YouTube video ID"
    )

    question: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="Question about the video"
    )


class CitationResponse(BaseModel):

    source_id: str

    timestamp_seconds: int

    url: Optional[str] = None

    text: Optional[str] = None


class ChatResponse(BaseModel):

    video_id: str

    question: str

    answer: str

    citations: list[CitationResponse] = []

    status: str
