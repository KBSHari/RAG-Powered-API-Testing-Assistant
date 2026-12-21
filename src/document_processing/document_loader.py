
from pathlib import Path


def load_documents(folder_path):
    """Load Markdown and text documents from a folder."""

    documents = []

    folder = Path(folder_path)

    # Check whether the folder exists
    if not folder.exists():
        print(f"Folder not found: {folder_path}")
        return documents

    # Read each supported document
    for file_path in folder.glob("*"):

        if file_path.is_file() and file_path.suffix.lower() in (".md", ".txt"):

            content = file_path.read_text(encoding="utf-8")

            documents.append({
                "filename": file_path.name,
                "content": content
            })

    return documents


# Run this file directly to test document loading
if __name__ == "__main__":

    documents = load_documents("data/documents")

    print(f"Documents loaded: {len(documents)}")

    for document in documents:
        print(f"\nFilename: {document['filename']}")
        print(f"Content length: {len(document['content'])} characters")
