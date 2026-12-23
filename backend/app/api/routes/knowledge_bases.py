
from fastapi import APIRouter, HTTPException, status
from backend.app.services.knowledge_base_deletion_service import (
    KnowledgeBaseDeletionService
)

from backend.app.schemas.knowledge_base_schema import (
    KnowledgeBaseCreateRequest,
    KnowledgeBaseResponse,
    AddVideoRequest,
    KnowledgeBaseVideoResponse,
    KnowledgeBaseChatRequest,
    KnowledgeBaseChatResponse,
)

from backend.app.services.knowledge_base_storage import (
    KnowledgeBaseStorage
)

from backend.app.services.knowledge_base_ingestion_service import (
    KnowledgeBaseIngestionService
)

from backend.app.services.rag_service import RAGService


router = APIRouter(
    prefix="/api/v1/knowledge-bases",
    tags=["Knowledge Bases"]
)


# --------------------------------------------------
# CREATE KNOWLEDGE BASE
# --------------------------------------------------

@router.post(
    "",
    response_model=KnowledgeBaseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_knowledge_base(
    request: KnowledgeBaseCreateRequest
):

    storage = KnowledgeBaseStorage()

    try:
        result = storage.create_knowledge_base(
            name=request.name,
            description=request.description
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
# --------------------------------------------------
# LIST ALL KNOWLEDGE BASES
# --------------------------------------------------

@router.get(
    "",
    response_model=list[KnowledgeBaseResponse]
)
def list_knowledge_bases():

    storage = KnowledgeBaseStorage()

    return storage.list_knowledge_bases()

# --------------------------------------------------
# ADD VIDEO TO KNOWLEDGE BASE
# --------------------------------------------------

@router.post(
    "/{knowledge_base_id}/videos",
    response_model=KnowledgeBaseVideoResponse,
    status_code=status.HTTP_201_CREATED
)
def add_video(
    knowledge_base_id: str,
    request: AddVideoRequest
):

    ingestion_service = KnowledgeBaseIngestionService()

    try:
        result = ingestion_service.ingest_video(
            knowledge_base_id=knowledge_base_id,
            video_url=str(request.video_url)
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


# --------------------------------------------------
# LIST VIDEOS IN KNOWLEDGE BASE
# --------------------------------------------------

@router.get(
    "/{knowledge_base_id}/videos",
    response_model=list[KnowledgeBaseVideoResponse]
)
def list_videos(
    knowledge_base_id: str
):

    storage = KnowledgeBaseStorage()

    try:
        storage.get_knowledge_base(knowledge_base_id)

        return storage.get_videos(
            knowledge_base_id
        )

    except (FileNotFoundError, ValueError) as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


# --------------------------------------------------
# CHAT WITH KNOWLEDGE BASE
# --------------------------------------------------

@router.post(
    "/{knowledge_base_id}/chat",
    response_model=KnowledgeBaseChatResponse
)
def chat_with_knowledge_base(
    knowledge_base_id: str,
    request: KnowledgeBaseChatRequest
):

    rag_service = RAGService()

    try:
        result = rag_service.ask_knowledge_base_question(
            knowledge_base_id=knowledge_base_id,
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


# --------------------------------------------------
# DELETE VIDEO FROM KNOWLEDGE BASE
# --------------------------------------------------

@router.delete(
    "/{knowledge_base_id}/videos/{video_id}"
)
def delete_video(
    knowledge_base_id: str,
    video_id: str
):
    deletion_service = KnowledgeBaseDeletionService()

    try:
        result = deletion_service.delete_video(
            knowledge_base_id=knowledge_base_id,
            video_id=video_id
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

