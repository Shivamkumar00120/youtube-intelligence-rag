
class ContextBuilder:
    """Build grounded context from retrieved transcript documents."""

    def build(self, documents: list, max_chunks: int = 6) -> dict:

        selected_documents = documents[:max_chunks]

        context_parts = []
        sources = []

        for index, document in enumerate(selected_documents, start=1):

            metadata = document.metadata or {}

            source_id = f"S{index}"
            text = document.page_content.strip()

            start = metadata.get("start")
            end = metadata.get("end")
            video_id = metadata.get("video_id")

            video_title = (
                metadata.get("video_title") or video_id or "Unknown video"
            )

            source_url = (
                metadata.get("source_url")
                or (
                    f"https://www.youtube.com/watch?v={video_id}"
                    if video_id else ""
                )
            )

            source = {
                "source_id": source_id,
                "video_id": video_id,
                "video_title": video_title,
                "source_url": source_url,
                "start": start,
                "end": end,
                "text": text,
            }

            sources.append(source)

            context_parts.append(
                f"[{source_id}]\n"
                f"Video: {video_title}\n"
                f"Video ID: {video_id}\n"
                f"Timestamp: {start} to {end} seconds\n"
                f"Transcript: {text}"
            )

        return {
            "context": "\n\n".join(context_parts),
            "sources": sources,
        }
