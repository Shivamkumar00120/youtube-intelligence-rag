
from backend.app.retrieval.query_rewriter import QueryRewriter


def main():
    rewriter = QueryRewriter()

    questions = [
        "What does it do?",
        "Explain how RAG works in this video.",
        "Why do we need vector databases?",
        "How does semantic search improve retrieval?"
    ]

    for question in questions:
        rewritten = rewriter.rewrite(question)

        print("\nOriginal question:")
        print(question)

        print("\nRewritten query:")
        print(rewritten)

        print("-" * 60)


if __name__ == "__main__":
    main()
