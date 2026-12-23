
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import URLError

from backend.app.ingestion.metadata_extractor import extract_video_id
from backend.app.ingestion.supadata_loader import SupadataTranscriptLoader

from backend.app.indexing.document_builder import TranscriptDocumentBuilder
from backend.app.indexing.chunking import TranscriptChunker
from backend.app.indexing.vector_store import FAISSVectorStore

from backend.app.services.knowledge_base_storage import KnowledgeBaseStorage


class KnowledgeBaseIngestionService:
    """
    Ingest YouTube videos into a shared knowledge-base FAISS index.
    """

    def __init__(self):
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
        self.storage = KnowledgeBaseStorage()

    def _fetch_video_title(self, video_url: str):
        """
        Retrieve the actual YouTube video title using oEmbed.
        Returns None if the title cannot be retrieved.
        """

        params = urlencode({
            "url": video_url,
            "format": "json"
        })

        oembed_url = (
            f"https://www.youtube.com/oembed?{params}"
        )

        request = Request(
            oembed_url,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        try:
            with urlopen(request, timeout=10) as response:
                data = json.loads(
                    response.read().decode("utf-8")
                )

            title = data.get("title")

            if isinstance(title, str) and title.strip():
                return title.strip()

        except (URLError, OSError, TimeoutError, ValueError):
            pass

        return None

    def _save_transcript(
        self,
        transcript_data: dict,
        transcript_path: Path
    ) -> None:
        temporary_path = transcript_path.with_suffix(".tmp")

        with open(temporary_path, "w", encoding="utf-8") as file:
            json.dump(
                transcript_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        temporary_path.replace(transcript_path)

    def _build_chunks(self, transcript_data: dict):
        document = self.document_builder.build_document(
            transcript_data
        )

        metadata = transcript_data["metadata"]

        document.metadata["video_title"] = (
            metadata.get("video_title") or metadata["video_id"]
        )

        chunks = self.chunker.split_document(
            document,
            transcript_data["segments"]
        )

        if not chunks:
            raise ValueError(
                "Transcript processing produced no chunks."
            )

        return chunks

    def _load_existing_chunks(self, videos: list):
        documents = []

        for video in videos:
            video_id = video["video_id"]

            transcript_path = (
                self.transcript_directory / f"{video_id}.json"
            )

            if not transcript_path.is_file():
                raise FileNotFoundError(
                    f"Transcript missing for existing video: {video_id}"
                )

            transcript_data = self.document_builder.load_transcript(
                transcript_path
            )

            if transcript_data["metadata"]["video_id"] != video_id:
                raise ValueError(
                    f"Transcript video ID mismatch: {video_id}"
                )

            # Reuse the title saved in the knowledge-base manifest
            # when the transcript metadata does not contain one.
            transcript_data["metadata"]["video_title"] = (
                transcript_data["metadata"].get("video_title")
                or video.get("video_title")
                or video_id
            )

            documents.extend(
                self._build_chunks(transcript_data)
            )

        return documents

    def ingest_video(
        self,
        knowledge_base_id: str,
        video_url: str
    ) -> dict:

        self.storage.get_knowledge_base(knowledge_base_id)

        video_id = extract_video_id(str(video_url))

        canonical_url = (
            f"https://www.youtube.com/watch?v={video_id}"
        )

        existing_videos = self.storage.get_videos(
            knowledge_base_id
        )

        if any(
            video.get("video_id") == video_id
            for video in existing_videos
        ):
            raise ValueError(
                "This video already exists in the knowledge base."
            )

        transcript_path = (
            self.transcript_directory / f"{video_id}.json"
        )

        if transcript_path.is_file():
            transcript_data = self.document_builder.load_transcript(
                transcript_path
            )

            if transcript_data["metadata"]["video_id"] != video_id:
                raise ValueError(
                    "Existing transcript does not match the requested video."
                )

        else:
            transcript_data = self.loader.fetch_transcript(
                str(video_url)
            )

        metadata = transcript_data["metadata"]

        # Preserve an existing title; otherwise fetch it from YouTube.
        video_title = metadata.get("video_title")

        if not video_title:
            video_title = self._fetch_video_title(canonical_url)

        if not video_title:
            video_title = video_id

        metadata["video_title"] = video_title

        # Save the title in the shared transcript file for future reuse.
        self._save_transcript(
            transcript_data,
            transcript_path
        )

        chunks = self._build_chunks(transcript_data)

        index_name = f"kb_{knowledge_base_id}"
        index_path = self.vector_store.store_directory / index_name

        if existing_videos and not index_path.exists():

            existing_chunks = self._load_existing_chunks(
                existing_videos
            )

            self.vector_store.create_index(
                documents=existing_chunks + chunks,
                index_name=index_name
            )

        else:
            self.vector_store.add_documents(
                documents=chunks,
                index_name=index_name
            )

        video_record = {
            "video_id": video_id,
            "video_url": canonical_url,
            "video_title": video_title,
            "language": metadata.get("language", "unknown"),
            "transcript_provider": metadata.get(
                "transcript_provider", "unknown"
            ),
            "total_segments": len(transcript_data["segments"]),
            "total_chunks": len(chunks),
            "index_name": index_name,
            "status": "completed"
        }

        self.storage.add_video(
            knowledge_base_id,
            video_record
        )

        return {
            "knowledge_base_id": knowledge_base_id,
            **video_record
        }
