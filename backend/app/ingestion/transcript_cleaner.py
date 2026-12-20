
import re
import html
from typing import Any


def clean_text(text: str) -> str:
    """
    Clean individual transcript text segments.
    """

    text = html.unescape(text)

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def clean_transcript(
    transcript_data: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """
    Clean transcript while preserving timestamps.
    """

    cleaned_segments = []

    for segment in transcript_data:

        text = clean_text(segment["text"])

        if not text:
            continue

        start = float(segment["start"])
        duration = float(segment["duration"])

        cleaned_segments.append({
            "text": text,
            "start": start,
            "duration": duration,
            "end": start + duration
        })

    return cleaned_segments
