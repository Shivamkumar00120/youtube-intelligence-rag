
import json
from pathlib import Path
from datetime import datetime, timezone

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
)

from backend.app.ingestion.metadata_extractor import (
    extract_video_id,
    build_video_metadata,
)

from backend.app.ingestion.transcript_cleaner import (
    clean_transcript,
)


class YouTubeTranscriptLoader:
    """
    Extract, clean and save YouTube transcripts.
    """

    def __init__(self, languages=None):

        self.languages = languages or ["en"]
        self.api = YouTubeTranscriptApi()

    def fetch_transcript(self, video_url: str) -> dict:

        video_id = extract_video_id(video_url)

        try:
            fetched_transcript = self.api.fetch(
                video_id,
                languages=self.languages
            )

            raw_segments = [
                {
                    "text": snippet.text,
                    "start": snippet.start,
                    "duration": snippet.duration,
                }
                for snippet in fetched_transcript
            ]

        except TranscriptsDisabled as exc:
            raise ValueError(
                "Transcripts are disabled for this video."
            ) from exc

        except NoTranscriptFound as exc:
            raise ValueError(
                f"No transcript found for languages: "
                f"{self.languages}"
            ) from exc

        except VideoUnavailable as exc:
            raise ValueError(
                "This YouTube video is unavailable."
            ) from exc

        except Exception as exc:
            raise RuntimeError(
                f"Transcript extraction failed: {exc}"
            ) from exc

        if not raw_segments:
            raise ValueError("The transcript is empty.")

        cleaned_segments = clean_transcript(raw_segments)

        metadata = build_video_metadata(
            video_id,
            video_url
        )

        metadata.update({
            "language": fetched_transcript.language,
            "language_code": fetched_transcript.language_code,
            "is_generated": fetched_transcript.is_generated,
            "total_segments": len(cleaned_segments),
            "ingested_at": datetime.now(
                timezone.utc
            ).isoformat(),
        })

        return {
            "metadata": metadata,
            "segments": cleaned_segments,
        }

    def save_transcript(
        self,
        transcript_data: dict
    ) -> str:

        project_root = Path(__file__).resolve().parents[3]

        output_dir = project_root / "data" / "transcripts"
        output_dir.mkdir(parents=True, exist_ok=True)

        video_id = transcript_data["metadata"]["video_id"]

        file_path = output_dir / f"{video_id}.json"

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(
                transcript_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        return str(file_path)
