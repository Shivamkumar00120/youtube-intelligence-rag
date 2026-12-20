
from backend.app.generation.llm_factory import get_llm


def main():

    llm = get_llm()

    response = llm.invoke(
        "Explain Retrieval Augmented Generation in 5 points."
    )

    print("\nOpenRouter Response:\n")
    print(response.content)


if __name__ == "__main__":
    main()
