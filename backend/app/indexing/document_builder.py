
import json
from pathlib import Path

from langchain_core.documents import Document


class TranscriptDocumentBuilder:
    """
    Convert saved YouTube transcript JSON
    into LangChain Documents.
    """

    def load_transcript(self, file_path: str) -> dict:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Transcript not found: {file_path}"
            )

        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    def build_document(self, transcript_data: dict) -> Document:

        metadata = transcript_data["metadata"]
        segments = transcript_data["segments"]

        if not segments:
            raise ValueError("Transcript contains no segments.")

        transcript_text = " ".join(
            segment["text"].strip()
            for segment in segments
            if segment["text"].strip()
        )

        if not transcript_text:
            raise ValueError("Transcript text is empty.")

        document_metadata = {
            "video_id": metadata["video_id"],
            "source_url": metadata["video_url"],
            "language": metadata.get("language", "unknown"),
            "transcript_provider": metadata.get(
                "transcript_provider", "unknown"
            ),
            "total_segments": len(segments)
        }

        return Document(
            page_content=transcript_text,
            metadata=document_metadata
        )

    def build_from_file(self, file_path: str) -> Document:

        transcript_data = self.load_transcript(file_path)

        return self.build_document(transcript_data)
