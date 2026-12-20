from fastapi import APIRouter, HTTPException

from backend.app.schemas.ingestion_schema import (
    IngestionRequest,
    IngestionResponse
)

from backend.app.services.ingestion_service import (
    IngestionService
)


router = APIRouter(
    prefix="/api/v1",
    tags=["Ingestion"]
)


@router.post(
    "/ingest",
    response_model=IngestionResponse
)
def ingest_video(request: IngestionRequest):

    try:

        service = IngestionService()

        result = service.ingest_video(
            str(request.video_url)
        )

        return result

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except Exception as error:

        # Detailed exception is available in server logs.
        print("INGESTION ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Video ingestion failed. Check the server logs."
        ) from error