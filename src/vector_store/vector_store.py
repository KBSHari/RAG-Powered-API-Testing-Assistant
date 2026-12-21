
import chromadb


DB_PATH = "chroma_db"
COLLECTION_NAME = "api_documentation"


def get_collection():
    """Create or retrieve a persistent ChromaDB collection."""

    client = chromadb.PersistentClient(path=DB_PATH)

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    return collection


def store_embeddings(chunks, embeddings):
    """Store document chunks and embeddings in ChromaDB."""

    # Check whether there is anything to store
    if not chunks:
        print("No chunks available to store.")
        return

    # Make sure every chunk has a matching embedding
    if len(chunks) != len(embeddings):
        raise ValueError("Number of chunks and embeddings does not match.")

    collection = get_collection()

    # Prepare all data for batch storage
    ids = []
    documents = []
    vectors = []
    metadatas = []

    for index, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

        filename = chunk["metadata"]["filename"]

        ids.append(f"{filename}_{index}")
        documents.append(chunk["content"])
        vectors.append(embedding.tolist())
        metadatas.append(chunk["metadata"])

    # Store all chunks in one operation
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=vectors,
        metadatas=metadatas
    )

    print(f"Stored {len(chunks)} chunks in ChromaDB.")


# Run this file directly to test vector storage
if __name__ == "__main__":

    from document_processing.document_loader import load_documents
    from document_processing.document_chunker import split_into_chunks
    from embeddings.embedding_generator import generate_embeddings

    documents = load_documents("data/documents")

    chunks = []

    for document in documents:
        chunks.extend(split_into_chunks(document))

    embeddings = generate_embeddings(chunks)

    store_embeddings(chunks, embeddings)
