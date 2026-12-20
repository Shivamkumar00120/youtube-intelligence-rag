
from pathlib import Path

from backend.app.indexing.document_builder import (
    TranscriptDocumentBuilder
)

from backend.app.indexing.chunking import (
    TranscriptChunker
)

from backend.app.indexing.vector_store import (
    FAISSVectorStore
)


def main():

    project_root = Path(__file__).resolve().parents[2]

    transcript_directory = (
        project_root / "data" / "transcripts"
    )

    transcript_files = list(
        transcript_directory.glob("*.json")
    )

    if not transcript_files:
        print("No transcript found.")
        print("Complete Phase 2 ingestion first.")
        return

    print("\nAVAILABLE TRANSCRIPTS")

    for index, file_path in enumerate(transcript_files):
        print(f"{index + 1}. {file_path.name}")

    choice = int(input("\nSelect transcript number: "))

    if choice < 1 or choice > len(transcript_files):
        print("Invalid selection.")
        return

    selected_file = transcript_files[choice - 1]

    # STEP 1: Document creation
    print("\n[1/4] Creating LangChain Document...")

    builder = TranscriptDocumentBuilder()

    transcript_data = builder.load_transcript(
        str(selected_file)
    )

    document = builder.build_document(
        transcript_data
    )

    print("Document created successfully.")

    # STEP 2: Chunking
    print("\n[2/4] Splitting transcript...")

    chunker = TranscriptChunker(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = chunker.split_document(
        document,
        transcript_data["segments"]
    )

    print("Total chunks:", len(chunks))

    print("\nFIRST TWO CHUNKS")

    for chunk in chunks[:2]:

        print("\nChunk ID:", chunk.metadata["chunk_id"])

        print(
            "Timestamp:",
            chunk.metadata["start"],
            "-",
            chunk.metadata["end"]
        )

        print("Text:", chunk.page_content[:200])

    # STEP 3: Embeddings + FAISS
    print("\n[3/4] Generating embeddings and indexing...")

    vector_store = FAISSVectorStore()

    video_id = transcript_data["metadata"]["video_id"]

    index_name = f"youtube_{video_id}"

    db = vector_store.create_index(
        documents=chunks,
        index_name=index_name
    )

    print("FAISS index created successfully.")

    # STEP 4: Search test
    print("\n[4/4] Testing similarity search...")

    query = input("\nEnter your test question: ").strip()

    if not query:
        print("Question cannot be empty.")
        return

    results = vector_store.similarity_search(
        vector_db=db,
        query=query,
        k=4
    )

    print("\nRETRIEVED DOCUMENTS")
    print("=" * 60)

    for rank, result in enumerate(results, start=1):

        print(f"\nRESULT {rank}")

        print("Video:", result.metadata["video_id"])

        print(
            "Timestamp:",
            result.metadata["start"],
            "-",
            result.metadata["end"]
        )

        print("Content:", result.page_content)

    # Test loading saved index
    print("\nTesting persistent index loading...")

    loaded_db = vector_store.load_index(index_name)

    print("FAISS index loaded successfully.")

    loaded_results = vector_store.similarity_search(
        loaded_db,
        query,
        k=4
    )

    print(
        "Retrieved documents after reload:",
        len(loaded_results)
    )

    print("\nPHASE 3 INDEXING PIPELINE COMPLETED!")


if __name__ == "__main__":
    main()
