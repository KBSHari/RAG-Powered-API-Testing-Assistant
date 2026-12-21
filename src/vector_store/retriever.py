
from embeddings.embedding_generator import model
from .vector_store import get_collection


def search_documents(question, top_k=2):
    """Retrieve relevant document chunks for a question."""

    # Check whether the question is empty
    if not question.strip():
        raise ValueError("Please enter a question.")

    # Check whether the number of results is valid
    if top_k < 1:
        raise ValueError("top_k must be greater than zero.")

    # Get the existing ChromaDB collection
    collection = get_collection()

    # Check whether the collection contains documents
    total_documents = collection.count()

    if total_documents == 0:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]],
            "ids": [[]]
        }

    # Do not request more results than the collection contains
    result_count = min(top_k, total_documents)

    # Convert the question into an embedding
    question_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    # Search for relevant document chunks
    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=result_count
    )

    return results


# Run this file directly to test document retrieval
if __name__ == "__main__":

    question = "Which API retrieves user details using an ID?"

    results = search_documents(question)

    for index, document in enumerate(results["documents"][0], start=1):

        metadata = results["metadatas"][0][index - 1]

        print(f"\nResult {index}")
        print(f"Source: {metadata['filename']}")
        print(f"Section: {metadata['section']}")
        print(f"Content:\n{document}")
