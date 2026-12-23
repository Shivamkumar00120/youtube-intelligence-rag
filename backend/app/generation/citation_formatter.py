
import re


class CitationFormatter:

    def format(self, answer: str, sources: list) -> dict:

        source_map = {
            source["source_id"]: source
            for source in sources
        }

        citations = []
        seen_sources = set()

        def replace_citation(match):

            source_id = f"S{match.group(1)}"
            source = source_map.get(source_id)

            if not source:
                return ""

            video_id = source.get("video_id")
            video_title = source.get("video_title")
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

            # Add each source only once to the citations list.
            if source_id not in seen_sources:

                citations.append({
                    "source_id": source_id,
                    "video_id": video_id,
                    "video_title": video_title,
                    "timestamp_seconds": timestamp,
                    "url": url,
                    "text": source.get("text", ""),
                })

                seen_sources.add(source_id)

            # Preserve every citation link in the generated answer.
            if url:
                return f"[{source_id}]({url})"

            return f"[{source_id}]"

        formatted_answer = re.sub(
            r"\[S(\d+)\]",
            replace_citation,
            answer
        )

        return {
            "answer": formatted_answer,
            "citations": citations,
        }
