
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional


class KnowledgeBaseCreateRequest(BaseModel):

    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Knowledge base name"
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )


class KnowledgeBaseResponse(BaseModel):

    knowledge_base_id: str

    name: str

    description: Optional[str] = None

    total_videos: int = 0

    status: str = "created"


class AddVideoRequest(BaseModel):

    video_url: HttpUrl


class KnowledgeBaseVideoResponse(BaseModel):

    video_id: str

    video_url: str

    video_title: Optional[str] = None

    language: str

    total_segments: int

    total_chunks: int

    status: str


class KnowledgeBaseChatRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=3,
        max_length=2000
    )


class KnowledgeBaseCitationResponse(BaseModel):

    source_id: str

    video_id: str

    video_title: Optional[str] = None

    timestamp_seconds: int

    url: Optional[str] = None

    text: Optional[str] = None


class KnowledgeBaseChatResponse(BaseModel):

    knowledge_base_id: str

    question: str

    answer: str

    citations: list[KnowledgeBaseCitationResponse] = Field(
        default_factory=list
    )

    status: str
