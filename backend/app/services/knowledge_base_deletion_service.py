
from pathlib import Path

from backend.app.services.knowledge_base_storage import (
    KnowledgeBaseStorage
)

from backend.app.indexing.vector_store import (
    FAISSVectorStore
)

from backend.app.indexing.document_builder import (
    TranscriptDocumentBuilder
)

from backend.app.indexing.chunking import (
    TranscriptChunker
)


class KnowledgeBaseDeletionService:
    """
    Remove a video from a knowledge base and rebuild
    its FAISS index using only the remaining videos.
    """

    def __init__(self):

        self.storage = KnowledgeBaseStorage()

        self.vector_store = FAISSVectorStore()

        self.document_builder = TranscriptDocumentBuilder()

        self.chunker = TranscriptChunker(
            chunk_size=1000,
            chunk_overlap=150
        )

        # Project-level transcript directory.
        project_root = Path(__file__).resolve().parents[3]

        self.transcript_directory = (
            project_root / "data" / "transcripts"
        )

    def _build_remaining_chunks(self, videos: list):
        """
        Reconstruct chunks for all videos that remain
        in the knowledge base.
        """

        documents = []

        for video in videos:

            video_id = video["video_id"]

            transcript_path = (
                self.transcript_directory /
                f"{video_id}.json"
            )

            if not transcript_path.is_file():
                raise FileNotFoundError(
                    f"Transcript missing for video: {video_id}"
                )

            transcript_data = self.document_builder.load_transcript(
                transcript_path
            )

            if transcript_data["metadata"]["video_id"] != video_id:
                raise ValueError(
                    f"Transcript video ID mismatch: {video_id}"
                )

            document = self.document_builder.build_document(
                transcript_data
            )

            document.metadata["video_title"] = (
                video.get("video_title")
                or transcript_data["metadata"].get("video_title")
                or video_id
            )

            chunks = self.chunker.split_document(
                document,
                transcript_data["segments"]
            )

            if not chunks:
                raise ValueError(
                    f"No chunks generated for video: {video_id}"
                )

            documents.extend(chunks)

        return documents

    def delete_video(
        self,
        knowledge_base_id: str,
        video_id: str
    ) -> dict:
        """
        Delete a video and rebuild the knowledge-base index.
        Original transcript files are preserved.
        """

        # Validate knowledge base and video.
        self.storage.get_knowledge_base(
            knowledge_base_id
        )

        existing_videos = self.storage.get_videos(
            knowledge_base_id
        )

        if not any(
            video.get("video_id") == video_id
            for video in existing_videos
        ):
            raise FileNotFoundError(
                "Video not found in this knowledge base."
            )

        remaining_videos = [
            video for video in existing_videos
            if video.get("video_id") != video_id
        ]

        index_name = f"kb_{knowledge_base_id}"

        # Rebuild the FAISS index before changing the manifest.
        if remaining_videos:

            remaining_chunks = self._build_remaining_chunks(
                remaining_videos
            )

            self.vector_store.rebuild_index(
                documents=remaining_chunks,
                index_name=index_name
            )

        else:
            # No videos remain, so remove the shared index.
            self.vector_store.delete_index(index_name)

        # Update the manifest only after index operation succeeds.
        result = self.storage.remove_video(
            knowledge_base_id=knowledge_base_id,
            video_id=video_id
        )

        return {
            **result,
            "remaining_videos": len(remaining_videos),
            "index_status": (
                "rebuilt" if remaining_videos else "deleted"
            )
        }
