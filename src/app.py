
import json
import streamlit as st

from pathlib import Path

from document_processing.document_loader import load_documents
from document_processing.document_chunker import split_into_chunks
from embeddings.embedding_generator import generate_embeddings
from vector_store.vector_store import store_embeddings
from vector_store.retriever import search_documents
from llm.answer_generator import generate_answer
from test_generation.test_scenario_generator import generate_test_scenarios
from postman.index_postman import index_postman_collection


# Page configuration
st.set_page_config(
    page_title="RAG-Powered API Testing Assistant",
    page_icon="🤖",
    layout="centered"
)


# Application heading
st.title("RAG-Powered API Testing Assistant")

st.write(
    "Ask questions about your API documentation "
    "or generate API test scenarios."
)


# --------------------------------------------------
# 1. Upload API Documentation
# --------------------------------------------------

st.divider()
st.subheader("Upload API Documentation")

uploaded_files = st.file_uploader(
    "Upload Markdown or text files",
    type=["md", "txt"],
    accept_multiple_files=True,
    key="documentation_upload"
)

if uploaded_files:

    document_folder = Path("data/documents")
    document_folder.mkdir(parents=True, exist_ok=True)

    for uploaded_file in uploaded_files:

        file_path = document_folder / uploaded_file.name

        file_path.write_bytes(uploaded_file.getvalue())

        st.success(f"Uploaded: {uploaded_file.name}")


# --------------------------------------------------
# 2. Upload Postman Collection
# --------------------------------------------------

st.divider()
st.subheader("Upload Postman Collection")

postman_files = st.file_uploader(
    "Upload Postman collection JSON files",
    type=["json"],
    accept_multiple_files=True,
    key="postman_upload"
)

if postman_files:

    postman_folder = Path("data/postman")
    postman_folder.mkdir(parents=True, exist_ok=True)

    for uploaded_file in postman_files:

        try:
            collection = json.loads(uploaded_file.getvalue())

            if (
                not isinstance(collection, dict)
                or not isinstance(collection.get("info"), dict)
                or not isinstance(collection.get("item"), list)
            ):
                st.error(
                    f"{uploaded_file.name} is not a valid Postman collection."
                )
                continue

            file_path = postman_folder / uploaded_file.name

            file_path.write_text(
                json.dumps(collection, indent=2),
                encoding="utf-8"
            )

            st.success(f"Uploaded: {uploaded_file.name}")

        except (json.JSONDecodeError, UnicodeDecodeError):
            st.error(f"{uploaded_file.name} contains invalid JSON.")


# --------------------------------------------------
# 3. Index API Documentation
# --------------------------------------------------

st.divider()
st.subheader("Document Indexing")

if st.button("Index Documents"):

    try:
        with st.spinner("Processing and indexing documents..."):

            documents = load_documents("data/documents")

            chunks = []

            for document in documents:
                chunks.extend(split_into_chunks(document))

            if not chunks:
                st.warning("No documents found to index.")

            else:
                embeddings = generate_embeddings(chunks)

                store_embeddings(chunks, embeddings)

                st.success(
                    f"Successfully indexed {len(chunks)} document chunks!"
                )

    except Exception as error:
        st.error(f"Document indexing failed: {error}")


# --------------------------------------------------
# 4. Index Postman Collections
# --------------------------------------------------

st.divider()
st.subheader("Postman Collection Indexing")

if st.button("Index Postman Collection"):

    postman_folder = Path("data/postman")

    collection_files = sorted(postman_folder.glob("*.json"))

    if not collection_files:
        st.warning("No Postman collection JSON files found.")

    else:
        successful_collections = 0

        with st.spinner("Processing and indexing Postman collections..."):

            for collection_file in collection_files:

                try:
                    indexed_count = index_postman_collection(
                        str(collection_file)
                    )

                    successful_collections += 1

                    st.success(
                        f"{collection_file.name}: "
                        f"Successfully indexed {indexed_count} chunks."
                    )

                except Exception as error:
                    st.error(
                        f"Failed to index {collection_file.name}: {error}"
                    )

        st.info(
            f"Successfully indexed {successful_collections} "
            f"out of {len(collection_files)} collections."
        )


# --------------------------------------------------
# 5. API Assistant
# --------------------------------------------------

st.divider()
st.subheader("API Assistant")

question = st.text_input(
    "Enter your question or test generation request",
    placeholder="What validations are configured for Get User?"
)


# --------------------------------------------------
# 6. Document Q&A
# --------------------------------------------------

if st.button("Ask Assistant", type="primary"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        try:
            with st.spinner(
                "Searching documentation and generating answer..."
            ):

                results = search_documents(question, top_k=10)

                answer = generate_answer(question, results)

            st.subheader("Answer")
            st.markdown(answer)

        except Exception as error:
            st.error(f"Unable to generate answer: {error}")


# --------------------------------------------------
# 7. API Test Scenario Generation
# --------------------------------------------------

if st.button("Generate API Test Scenarios"):

    if not question.strip():
        st.warning("Please enter a test generation request.")

    else:
        try:
            with st.spinner(
                "Analyzing API information and generating test scenarios..."
            ):

                results = search_documents(question, top_k=10)

                scenarios = generate_test_scenarios(question, results)

            st.subheader("Generated API Test Scenarios")
            st.markdown(scenarios)

        except Exception as error:
            st.error(f"Unable to generate test scenarios: {error}")
