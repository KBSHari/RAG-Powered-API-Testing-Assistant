
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables
load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_answer(question, retrieved_results):
    """Generate an answer using retrieved API documentation."""

    # Check whether the question is empty
    if not question.strip():
        return "Please enter a question."

    # Get retrieved documents and their metadata
    documents = retrieved_results.get("documents", [[]])[0]
    metadatas = retrieved_results.get("metadatas", [[]])[0]

    # Check whether relevant documents were found
    if not documents:
        return "I couldn't find relevant information in the available documentation."

    context_parts = []
    source_list = []

    # Prepare documentation context and source references
    for index, document in enumerate(documents):

        metadata = metadatas[index] if index < len(metadatas) else {}

        filename = metadata.get("filename", "Unknown")
        section = metadata.get("section", "Unknown")

        context_parts.append(
            f"[Source {index + 1}]\n"
            f"Document: {filename}\n"
            f"Section: {section}\n"
            f"Content:\n{document}"
        )

        source_list.append(
            f"[{index + 1}] {filename} - {section}"
        )

    # Combine retrieved documentation
    context = "\n\n".join(context_parts)

    # Prepare Gemini prompt
    prompt = f"""
You are an API documentation assistant.

Answer the user's question using only the provided documentation.

Rules:
- Do not invent API behavior or business rules.
- Do not use external knowledge.
- If the documentation does not contain the answer, clearly say so.
- Keep the answer concise and clear.
- Include source citations using [Source 1], [Source 2], etc.

Documentation:
{context}

User question:
{question}
"""

    # Generate answer using Gemini
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.1,
            max_output_tokens=500
        )
    )

    answer = response.text

    if not answer:
        answer = "Gemini did not return an answer."

    # Add source references to the answer
    sources = "\n".join(source_list)

    return f"{answer}\n\nSources:\n{sources}"
