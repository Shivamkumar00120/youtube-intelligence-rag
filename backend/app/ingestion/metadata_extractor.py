
from urllib.parse import urlparse, parse_qs
import re


def extract_video_id(url: str) -> str:
    """
    Extract and validate a YouTube video ID.
    Supports watch, shorts, embed, live and youtu.be URLs.
    """

    parsed = urlparse(url.strip())
    hostname = (parsed.hostname or "").lower()

    if hostname in {"youtu.be", "www.youtu.be"}:
        video_id = parsed.path.strip("/").split("/")[0]

    elif hostname in {
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com",
        "music.youtube.com",
        "youtube-nocookie.com",
        "www.youtube-nocookie.com",
    }:
        if parsed.path == "/watch":
            video_id = parse_qs(parsed.query).get("v", [""])[0]

        elif re.match(r"^/(shorts|embed|live)/", parsed.path):
            video_id = parsed.path.split("/")[2]

        else:
            raise ValueError("Unsupported YouTube URL format.")

    else:
        raise ValueError("Please provide a valid YouTube URL.")

    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
        raise ValueError("Invalid YouTube video ID.")

    return video_id


def build_video_metadata(video_id: str, source_url: str) -> dict:
    return {
        "video_id": video_id,
        "source_url": source_url,
        "video_url": (
            f"https://www.youtube.com/watch?v={video_id}"
        ),
    }
