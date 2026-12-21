
import re


def split_into_chunks(document):
    """Split Markdown documentation using level-two headings."""

    content = document["content"]
    filename = document["filename"]

    # Split the document whenever a level-two heading is found
    sections = re.split(
        r"(?=^##\s+)",
        content,
        flags=re.MULTILINE
    )

    chunks = []

    for section in sections:

        section = section.strip()

        if not section:
            continue

        # Get the first line of the section
        heading = section.splitlines()[0].strip()

        # Use Introduction for content before the first section heading
        if not heading.startswith("## "):
            section_name = "Introduction"
        else:
            section_name = heading.lstrip("#").strip()

        chunks.append({
            "content": section,
            "metadata": {
                "filename": filename,
                "section": section_name
            }
        })

    return chunks


# Run this file directly to test document chunking
if __name__ == "__main__":

    from .document_loader import load_documents

    documents = load_documents("data/documents")

    all_chunks = []

    for document in documents:
        all_chunks.extend(split_into_chunks(document))

    print(f"Total chunks created: {len(all_chunks)}")

    for index, chunk in enumerate(all_chunks, start=1):
        print(f"\nChunk {index}")
        print(f"Filename: {chunk['metadata']['filename']}")
        print(f"Section: {chunk['metadata']['section']}")
        print(f"Content length: {len(chunk['content'])} characters")
