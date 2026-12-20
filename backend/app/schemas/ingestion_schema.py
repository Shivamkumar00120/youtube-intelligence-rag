from pydantic import BaseModel, Field, HttpUrl


class IngestionRequest(BaseModel):

    video_url: HttpUrl


class IngestionResponse(BaseModel):

    video_id: str
    video_url: str
    language: str
    transcript_provider: str
    total_segments: int
    total_chunks: int
    transcript_path: str
    index_name: str
    status: str