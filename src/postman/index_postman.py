
from pathlib import Path

from postman.postman_loader import load_postman_collection
from postman.postman_parser import parse_postman_collection
from postman.postman_chunker import convert_requests_to_chunks
from embeddings.embedding_generator import generate_embeddings
from vector_store.vector_store import store_embeddings


def index_postman_collection(file_path):
    """Load, process, and index a Postman collection."""

    # Load the Postman collection
    collection = load_postman_collection(file_path)

    # Extract API requests
    requests = parse_postman_collection(collection)

    if not requests:
        raise ValueError("No API requests found in the Postman collection.")

    # Convert API requests into searchable chunks
    chunks = convert_requests_to_chunks(requests)

    if not chunks:
        raise ValueError("No chunks generated from the Postman collection.")

    # Use the actual collection filename in the metadata
    filename = Path(file_path).name

    for chunk in chunks:
        chunk["metadata"]["filename"] = filename

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Store chunks and embeddings in ChromaDB
    store_embeddings(chunks, embeddings)

    return len(chunks)


# Run this file directly to test Postman indexing
if __name__ == "__main__":

    file_path = "data/postman/sample-api-collection.json"

    indexed_count = index_postman_collection(file_path)

    print(f"Successfully indexed {indexed_count} Postman chunks.")
