import json

from app.services.ai.client import generate_text
from app.services.ai.prompts import EXTRACTION_PROMPT


def extract_document_data(text: str) -> dict:
    """Extract structured information from document text."""

    if not text.strip():
        return {}

    prompt = EXTRACTION_PROMPT.format(
        text=text[:16000]
    )

    result = generate_text(prompt)

    # Remove markdown code fences if the model adds them.
    cleaned = result.strip()

    if cleaned.startswith("```json"):
        cleaned = cleaned[7:]

    if cleaned.startswith("```"):
        cleaned = cleaned[3:]

    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]

    cleaned = cleaned.strip()

    try:
        data = json.loads(cleaned)

        if not isinstance(data, dict):
            return {
                "raw_response": result,
            }

        return data

    except json.JSONDecodeError:
        return {
            "raw_response": result,
        }