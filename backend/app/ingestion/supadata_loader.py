
import requests

from backend.app.core.config import settings
from backend.app.ingestion.metadata_extractor import (
    extract_video_id,
    build_video_metadata,
)
from backend.app.ingestion.transcript_cleaner import (
    clean_transcript,
)


class SupadataTranscriptLoader:
    """
    Fetch YouTube transcripts using Supadata API.
    """

    BASE_URL = "https://api.supadata.ai/v1/transcript"

    def __init__(self, languages=None):

        self.languages = languages or ["en"]

        if not settings.supadata_api_key:
            raise ValueError(
                "SUPADATA_API_KEY is missing in .env"
            )

        self.headers = {
            "x-api-key": settings.supadata_api_key
        }

    def fetch_transcript(self, video_url: str) -> dict:

        video_id = extract_video_id(video_url)

        params = {
            "url": video_url,
            "lang": self.languages[0],
            "mode": "native"
        }

        try:
            response = requests.get(
                self.BASE_URL,
                headers=self.headers,
                params=params,
                timeout=45
            )

            response.raise_for_status()
            data = response.json()

        except requests.RequestException as exc:
            raise RuntimeError(
                f"Supadata API request failed: {exc}"
            ) from exc

        except ValueError as exc:
            raise RuntimeError(
                "Supadata returned an invalid JSON response."
            ) from exc

        content = data.get("content")

        if not isinstance(content, list) or not content:
            raise ValueError(
                "No transcript segments were returned."
            )

        raw_segments = []

        for segment in content:

            # Supadata timestamps are in milliseconds.
            start = float(segment["offset"]) / 1000
            duration = float(segment["duration"]) / 1000

            raw_segments.append({
                "text": segment["text"],
                "start": start,
                "duration": duration
            })

        cleaned_segments = clean_transcript(raw_segments)

        metadata = build_video_metadata(
            video_id,
            video_url
        )

        metadata.update({
            "language": data.get("lang", self.languages[0]),
            "available_languages": data.get(
                "availableLangs", []
            ),
            "total_segments": len(cleaned_segments),
            "transcript_provider": "supadata",
        })

        return {
            "metadata": metadata,
            "segments": cleaned_segments
        }
