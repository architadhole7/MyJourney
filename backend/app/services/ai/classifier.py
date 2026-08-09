from app.services.ai.client import generate_text
from app.services.ai.prompts import CLASSIFICATION_PROMPT


VALID_CATEGORIES = {
    "certificate",
    "resume",
    "project_report",
    "internship_letter",
    "unknown",
}


def classify_document(text: str) -> str:
    """Classify extracted document text."""

    if not text.strip():
        return "unknown"

    prompt = CLASSIFICATION_PROMPT.format(
        text=text[:12000]
    )

    result = generate_text(prompt)

    category = result.strip().lower()

    if category not in VALID_CATEGORIES:
        return "unknown"

    return category