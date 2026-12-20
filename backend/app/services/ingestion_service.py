from pathlib import Path
import json

from backend.app.ingestion.supadata_loader import (
    SupadataTranscriptLoader
)

from backend.app.ingestion.metadata_extractor import (
    extract_video_id
)

from backend.app.indexing.document_builder import (
    TranscriptDocumentBuilder
)

from backend.app.indexing.chunking import (
    TranscriptChunker
)

from backend.app.indexing.vector_store import (
    FAISSVectorStore
)


class IngestionService:
    """
    Handles the complete YouTube transcript ingestion
    and FAISS indexing pipeline.
    """

    def __init__(self):

        # Project root directory
        self.project_root = Path(__file__).resolve().parents[3]

        self.transcript_directory = (
            self.project_root / "data" / "transcripts"
        )

        self.transcript_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.loader = SupadataTranscriptLoader(
            languages=["en"]
        )

        self.document_builder = TranscriptDocumentBuilder()

        self.chunker = TranscriptChunker(
            chunk_size=1000,
            chunk_overlap=150
        )

        self.vector_store = FAISSVectorStore()

    def ingest_video(self, video_url: str) -> dict:
        """
        Fetch transcript, save it, create chunks,
        generate embeddings and save the FAISS index.
        """

        # STEP 1: Extract video ID
        video_id = extract_video_id(video_url)

        # STEP 2: Fetch transcript
        transcript_data = self.loader.fetch_transcript(
            video_url
        )

        # STEP 3: Save transcript JSON
        transcript_path = (
            self.transcript_directory / f"{video_id}.json"
        )

        with open(
            transcript_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                transcript_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        # STEP 4: Build LangChain document
        document = self.document_builder.build_document(
            transcript_data
        )

        # STEP 5: Generate chunks
        chunks = self.chunker.split_document(
            document,
            transcript_data["segments"]
        )

        if not chunks:
            raise ValueError(
                "Transcript processing produced no chunks."
            )

        # STEP 6: Create FAISS index
        index_name = f"youtube_{video_id}"

        self.vector_store.create_index(
            documents=chunks,
            index_name=index_name
        )

        # STEP 7: Return ingestion information
        metadata = transcript_data["metadata"]

        return {
            "video_id": video_id,
            "video_url": video_url,
            "language": metadata["language"],
            "transcript_provider": metadata["transcript_provider"],
            "total_segments": len(transcript_data["segments"]),
            "total_chunks": len(chunks),
            "transcript_path": str(transcript_path),
            "index_name": index_name,
            "status": "completed"
        }