
from backend.app.retrieval.retrieval_pipeline import RetrievalPipeline
from backend.app.generation.generation_pipeline import GenerationPipeline


def extract_documents(retrieval_result):

    # Support both a list of Documents and a dictionary result.
    if isinstance(retrieval_result, list):
        return retrieval_result

    if isinstance(retrieval_result, dict):
        documents = retrieval_result.get("documents")

        if documents is not None:
            return documents

    raise ValueError(
        "Could not extract documents from Phase 4 retrieval result. "
        "Check the return format of RetrievalPipeline.retrieve()."
    )


def main():

    print("\n" + "=" * 60)
    print("YOUTUBE INTELLIGENCE - PHASE 5 TEST")
    print("=" * 60)

    video_id = input("Enter YouTube video ID: ").strip()

    if not video_id:
        print("Video ID cannot be empty.")
        return

    question = input("\nEnter your question: ").strip()

    if not question:
        print("Question cannot be empty.")
        return

    # Phase 4: Retrieval.
    print("\n[1/3] Retrieving transcript evidence...")

    retrieval_pipeline = RetrievalPipeline(video_id)
    retrieval_result = retrieval_pipeline.retrieve(question)

    documents = extract_documents(retrieval_result)

    print(f"Retrieved documents: {len(documents)}")

    if not documents:
        print("No relevant documents found.")
        return

    # Phase 5: Generation.
    print("\n[2/3] Generating grounded answer...")

    generation_pipeline = GenerationPipeline()

    result = generation_pipeline.generate_answer(
        question=question,
        documents=documents,
    )

    # Display final answer.
    print("\n[3/3] Final answer")
    print("=" * 60)
    print(result["answer"])

    print("\nStatus:", result["status"])

    print("\nCitations:")
    if not result["citations"]:
        print("No citations generated.")

    for citation in result["citations"]:
        print(
            f"\nSource: {citation['source_id']}"
            f"\nTimestamp: {citation['timestamp_seconds']} seconds"
            f"\nURL: {citation['url']}"
        )

    print("\nValidation:")
    print(result["validation"])

    print("\n" + "=" * 60)
    print("PHASE 5 TEST FINISHED")
    print("=" * 60)


if __name__ == "__main__":
    main()
