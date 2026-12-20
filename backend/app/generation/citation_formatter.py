
import re


class CitationFormatter:

    def format(self, answer: str, sources: list) -> dict:

        source_map = {
            source["source_id"]: source
            for source in sources
        }

        citations = []

        def replace_citation(match):

            source_id = f"S{match.group(1)}"
            source = source_map.get(source_id)

            if not source:
                return ""

            video_id = source.get("video_id")
            start = source.get("start")
            source_url = source.get("source_url", "")

            timestamp = int(float(start or 0))

            if video_id:
                url = (
                    f"https://www.youtube.com/watch?v="
                    f"{video_id}&t={timestamp}s"
                )
            elif source_url:
                separator = "&" if "?" in source_url else "?"
                url = f"{source_url}{separator}t={timestamp}s"
            else:
                url = None

            citation = {
                "source_id": source_id,
                "timestamp_seconds": timestamp,
                "url": url,
                "text": source.get("text", ""),
            }

            citations.append(citation)

            if url:
                return f"[{source_id}]({url})"

            return f"[{source_id}]"

        formatted_answer = re.sub(
            r"\[S(\d+)\]",
            replace_citation,
            answer,
        )

        return {
            "answer": formatted_answer,
            "citations": citations,
        }
