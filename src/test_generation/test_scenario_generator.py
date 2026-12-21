
from pathlib import Path

from google.genai import types

from llm.answer_generator import client, MODEL_NAME


PROMPT_PATH = (
    Path(__file__).parents[1]
    / "prompts"
    / "api_test_scenario_prompt.md"
)


def generate_test_scenarios(question, retrieved_results):
    """Generate API test scenarios using retrieved information."""

    # Check whether the user request is empty
    if not question.strip():
        return "Please enter a test generation request."

    # Get retrieved documents and metadata
    documents = retrieved_results.get("documents", [[]])[0]
    metadatas = retrieved_results.get("metadatas", [[]])[0]

    # Check whether relevant information was found
    if not documents:
        return "No relevant API information found."

    # Load the test scenario generation prompt
    if not PROMPT_PATH.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {PROMPT_PATH}"
        )

    prompt_template = PROMPT_PATH.read_text(encoding="utf-8")

    context_parts = []

    # Prepare retrieved information with source references
    for index, document in enumerate(documents):

        metadata = metadatas[index] if index < len(metadatas) else {}

        context_parts.append(
            f"[Source {index + 1}]\n"
            f"Source Type: {metadata.get('source_type', 'documentation')}\n"
            f"Document: {metadata.get('filename', 'Unknown')}\n"
            f"Section: {metadata.get('section', 'Unknown')}\n"
            f"Content:\n{document}"
        )

    # Combine retrieved information
    context = "\n\n".join(context_parts)

    # Prepare the complete Gemini prompt
    full_prompt = f"""
{prompt_template}

# Retrieved Information

{context}

# User Request

{question}
"""

    # Generate API test scenarios
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=full_prompt,
        config=types.GenerateContentConfig(
            temperature=0.1,
            max_output_tokens=1500
        )
    )

    # Return the generated scenarios
    return response.text or "Gemini did not return test scenarios."
