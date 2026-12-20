
from langchain_core.documents import Document
from flashrank import Ranker, RerankRequest


class FlashRankReranker:

    def __init__(
        self,
        model_name: str = "ms-marco-MiniLM-L-12-v2"
    ):
        self.ranker = Ranker(model_name=model_name)

    def rerank(
        self,
        query: str,
        documents: list[Document],
        top_n: int = 5
    ) -> list[Document]:

        if not documents:
            return []

        passages = []

        for index, document in enumerate(documents):

            passages.append({
                "id": index,
                "text": document.page_content,
                "meta": document.metadata
            })

        request = RerankRequest(
            query=query,
            passages=passages
        )

        ranked_results = self.ranker.rerank(request)

        final_documents = []

        for result in ranked_results[:top_n]:

            document = documents[int(result["id"])]

            document.metadata["rerank_score"] = float(
                result["score"]
            )

            final_documents.append(document)

        return final_documents
