
from backend.app.retrieval.retrieval_pipeline import RetrievalPipeline

video_id = input("Enter video ID: ").strip()

question = input(
    "Enter a question related to the video: "
).strip()

pipeline = RetrievalPipeline(video_id)

result = pipeline.retrieve(question)

if isinstance(result, dict):
    documents = result.get("documents", [])
else:
    documents = result

print("\n" + "=" * 60)
print("RETRIEVED CHUNKS")
print("=" * 60)

for document in documents:

    metadata = document.metadata or {}

    print("\nChunk ID:", metadata.get("chunk_id"))
    print("Video ID:", metadata.get("video_id"))
    print("Timestamp:", metadata.get("start"), "-", metadata.get("end"))
    print("Content:")
    print(document.page_content)
    print("-" * 60)
