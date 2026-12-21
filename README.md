# RAG-Powered API Testing Assistant

An AI-powered assistant that helps QA engineers understand API documentation, analyze Postman collections, and generate API test scenarios using Retrieval-Augmented Generation (RAG).

## Features

- Upload API documentation (`.md`, `.txt`).
- Upload Postman collections (`.json`).
- Search API information using semantic retrieval.
- Get AI-generated answers with source references.
- Generate positive and negative API test scenarios.
- Protect selected sensitive authentication and header values.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Sentence Transformers
- ChromaDB
- Retrieval-Augmented Generation (RAG)

## Project Structure

```text
RAG-Powered API/
├── data/
│   ├── documents/
│   └── postman/
├── src/
│   ├── document_processing/
│   ├── embeddings/
│   ├── vector_store/
│   ├── llm/
│   ├── postman/
│   ├── test_generation/
│   ├── prompts/
│   ├── app.py
│   └── main.py
├── .env
├── .gitignore
└── README.md
```

## Setup and Run

**1. Install dependencies**

```bash
pip install streamlit chromadb sentence-transformers pypdf python-dotenv google-genai
```

**2. Configure Gemini API key**

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**3. Run the application**

```powershell
$env:PYTHONPATH = "$PWD\src"
streamlit run src/app.py
```

## Future Enhancements

- Unified AI-powered API testing agent.
- API test execution using Newman.
- Test reporting and performance optimization.

**Goal:** Reduce manual QA effort through AI-powered API understanding and test scenario generation.