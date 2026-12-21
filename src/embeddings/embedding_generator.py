
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Load the embedding model once
model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(chunks):
    """Generate numerical embeddings for document chunks."""

    # Return an empty list if there are no chunks
    if not chunks:
        return []

    # Extract text from each chunk
    texts = [chunk["content"] for chunk in chunks]

    # Generate embeddings using the loaded model
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    return embeddings


# Run this file directly to test embedding generation
if __name__ == "__main__":

    from document_processing.document_loader import load_documents
    from document_processing.document_chunker import split_into_chunks

    documents = load_documents("data/documents")

    chunks = []

    for document in documents:
        chunks.extend(split_into_chunks(document))

    embeddings = generate_embeddings(chunks)

    print(f"Total chunks: {len(chunks)}")
    print(f"Total embeddings: {len(embeddings)}")

    if len(embeddings) > 0:
        print(f"Vector dimensions: {len(embeddings[0])}")
    else:
        print("No embeddings generated.")
