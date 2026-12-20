
from backend.app.ingestion.supadata_loader import (
    SupadataTranscriptLoader
)


def main():

    video_url = input(
        "Enter YouTube video URL: "
    ).strip()

    loader = SupadataTranscriptLoader(
        languages=["en"]
    )

    try:

        print("\nFetching transcript using Supadata...")

        transcript_data = loader.fetch_transcript(
            video_url
        )

        metadata = transcript_data["metadata"]
        segments = transcript_data["segments"]

        print("\nTRANSCRIPT SUCCESSFULLY FETCHED")

        print("\nVIDEO INFORMATION")
        print("------------------------------")
        print("Video ID:", metadata["video_id"])
        print("Language:", metadata["language"])
        print("Provider:", metadata["transcript_provider"])
        print("Total Segments:", metadata["total_segments"])

        print("\nFIRST 5 SEGMENTS")
        print("------------------------------")

        for segment in segments[:5]:

            print(
                f"[{segment['start']:.2f}s - "
                f"{segment['end']:.2f}s] "
                f"{segment['text']}"
            )

        print("\nSaving transcript...")

        # Reuse the existing save method.
        from backend.app.ingestion.youtube_loader import (
            YouTubeTranscriptLoader
        )

        saver = YouTubeTranscriptLoader()

        file_path = saver.save_transcript(
            transcript_data
        )

        print("\nSaved successfully:", file_path)

    except (ValueError, RuntimeError) as error:

        print("\nINGESTION ERROR:", error)


if __name__ == "__main__":
    main()
