
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class TranscriptChunker:
    """
    Split transcript into overlapping chunks
    while preserving YouTube timestamps.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 150
    ):

        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive.")

        if not 0 <= chunk_overlap < chunk_size:
            raise ValueError(
                "chunk_overlap must be smaller than chunk_size."
            )

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""],
            length_function=len,
            add_start_index=False
        )

    def split_document(
        self,
        document: Document,
        segments: list[dict]
    ) -> list[Document]:

        full_text = document.page_content

        # Build character positions for each transcript segment.
        segment_positions = []
        cursor = 0

        for segment in segments:

            segment_text = segment["text"].strip()

            if not segment_text:
                continue

            start_position = cursor
            end_position = start_position + len(segment_text)

            segment_positions.append({
                "char_start": start_position,
                "char_end": end_position,
                "start": float(segment["start"]),
                "end": float(segment["end"])
            })

            cursor = end_position + 1

        split_texts = self.splitter.split_text(full_text)

        chunks = []
        search_cursor = 0

        for index, chunk_text in enumerate(split_texts):

            char_start = full_text.find(
                chunk_text,
                search_cursor
            )

            if char_start == -1:
                char_start = full_text.find(chunk_text)

            if char_start == -1:
                raise ValueError(
                    "Unable to map chunk to transcript position."
                )

            char_end = char_start + len(chunk_text)

            overlapping_segments = [
                item for item in segment_positions
                if (
                    item["char_end"] > char_start
                    and item["char_start"] < char_end
                )
            ]

            if not overlapping_segments:
                raise ValueError(
                    f"Timestamp mapping failed for chunk {index}."
                )

            chunk_start_time = min(
                item["start"] for item in overlapping_segments
            )

            chunk_end_time = max(
                item["end"] for item in overlapping_segments
            )

            metadata = {
                **document.metadata,
                "chunk_index": index,
                "chunk_id": (
                    f"{document.metadata['video_id']}_{index}"
                ),
                "start": chunk_start_time,
                "end": chunk_end_time,
                "text_length": len(chunk_text)
            }

            chunks.append(
                Document(
                    page_content=chunk_text,
                    metadata=metadata
                )
            )

            # Allow the next chunk to overlap this one.
            search_cursor = char_start + 1

        return chunks
