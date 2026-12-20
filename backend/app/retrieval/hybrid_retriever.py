
import hashlib
from collections import defaultdict

from langchain_core.documents import Document


class HybridRetriever:

    def __init__(self, rrf_constant: int = 60):
        self.rrf_constant = rrf_constant

    @staticmethod
    def _document_key(document: Document) -> str:
        metadata = document.metadata

        chunk_id = metadata.get("chunk_id")

        if chunk_id:
            return str(chunk_id)

        video_id = metadata.get("video_id", "")

        content_hash = hashlib.sha1(
            document.page_content.encode("utf-8")
        ).hexdigest()

        return f"{video_id}_{content_hash}"

    def fuse(
        self,
        result_lists: list[list[Document]]
    ) -> list[Document]:

        scores = defaultdict(float)
        documents = {}

        for result_list in result_lists:

            for rank, document in enumerate(result_list, start=1):

                key = self._document_key(document)

                scores[key] += (
                    1.0 / (self.rrf_constant + rank)
                )

                documents[key] = document

        ranked_keys = sorted(
            scores,
            key=lambda key: scores[key],
            reverse=True
        )

        results = []

        for key in ranked_keys:
            document = documents[key]

            document.metadata["rrf_score"] = scores[key]

            results.append(document)

        return results
