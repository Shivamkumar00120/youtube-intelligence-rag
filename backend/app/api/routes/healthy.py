
from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/")
def root():

    return {
        "message": "Welcome to YouTube Intelligence API",
        "version": "1.0.0"
    }


@router.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "YouTube Intelligence RAG API"
    }



from pathlib import Path
from fastapi import HTTPException


@router.get("/api/v1/videos/{video_id}")
def video_status(video_id: str):

    if len(video_id) != 11:
        raise HTTPException(
            status_code=400,
            detail="Invalid YouTube video ID."
        )

    project_root = Path.cwd()

    transcript_path = (
        project_root
        / "data"
        / "transcripts"
        / f"{video_id}.json"
    )

    index_path = (
        project_root
        / "data"
        / "vector_store"
        / f"youtube_{video_id}"
        / "index.faiss"
    )

    transcript_exists = transcript_path.exists()
    index_exists = index_path.exists()

    return {
        "video_id": video_id,
        "transcript_available": transcript_exists,
        "index_available": index_exists,
        "ready_for_chat": transcript_exists and index_exists
    }
