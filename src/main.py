
from vector_store.retriever import search_documents
from llm.answer_generator import generate_answer


def main():
    """Run the RAG assistant from the command line."""

    print("RAG-Powered API Testing Assistant")
    print("---------------------------------")

    question = input("\nEnter your question: ").strip()

    if not question:
        print("Please enter a question.")
        return

    try:
        # Retrieve relevant documentation
        results = search_documents(question, top_k=2)

        # Generate an answer using Gemini
        answer = generate_answer(question, results)

        print("\nAnswer:")
        print(answer)

    except Exception as error:
        print(f"\nSomething went wrong: {error}")


if __name__ == "__main__":
    main()
