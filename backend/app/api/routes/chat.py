
from fastapi import APIRouter, HTTPException

from backend.app.schemas.chat_schema import (
    ChatRequest,
    ChatResponse
)

from backend.app.services.rag_service import RAGService


router = APIRouter(
    prefix="/api/v1",
    tags=["Chat"]
)

rag_service = RAGService()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        result = rag_service.ask_question(
            video_id=request.video_id,
            question=request.question
        )

        return result

    except FileNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing the question."
        ) from error
