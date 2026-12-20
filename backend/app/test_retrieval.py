
from backend.app.retrieval.retrieval_pipeline import RetrievalPipeline


def format_timestamp(seconds):

    if seconds is None:
        return "Unknown"

    seconds = int(float(seconds))

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    remaining_seconds = seconds % 60

    if hours:
        return f"{hours:02}:{minutes:02}:{remaining_seconds:02}"

    return f"{minutes:02}:{remaining_seconds:02}"


def main():

    # Use the same video ID that was indexed in Phase 3.
    video_id = input("Enter indexed YouTube video ID: ").strip()

    pipeline = RetrievalPipeline(
        video_id=video_id,
        vector_k=5,
        keyword_k=5,
        final_k=5
    )

    print("\nRetrieval pipeline initialized successfully!")

    while True:

        question = input(
            "\nEnter your question (or type exit): "
        ).strip()

        if question.lower() == "exit":
            break

        try:

            result = pipeline.retrieve(question)

            print("\n" + "=" * 70)
            print("ORIGINAL QUESTION:")
            print(result["original_query"])

            print("\nREWRITTEN QUESTION:")
            print(result["rewritten_query"])

            print("\nSEARCH QUERIES:")

            for query in result["search_queries"]:
                print("-", query)

            print("\nHYBRID CANDIDATES:")
            print(result["candidate_count"])

            print("\nFINAL RERANKED RESULTS:")
            print("=" * 70)

            for index, doc in enumerate(
                result["documents"],
                start=1
            ):

                metadata = doc.metadata

                start = format_timestamp(
                    metadata.get("start")
                )

                end = format_timestamp(
                    metadata.get("end")
                )

                print(f"\nRESULT {index}")

                print(
                    f"Timestamp: {start} - {end}"
                )

                print(
                    "Chunk ID:",
                    metadata.get("chunk_id", "Unknown")
                )

                print(
                    "RRF Score:",
                    metadata.get("rrf_score", "Unknown")
                )

                print(
                    "Rerank Score:",
                    metadata.get("rerank_score", "Unknown")
                )

                print("\nContent:")
                print(doc.page_content)

                print("-" * 70)

        except Exception as error:

            print("\nRetrieval error:", str(error))


if __name__ == "__main__":
    main()
