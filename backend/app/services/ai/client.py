from google import genai

from app.config.settings import settings


client = genai.Client(
    api_key=settings.google_api_key
)


MODEL_NAME = "gemini-2.5-flash"


def generate_text(prompt: str) -> str:
    """Generate a text response from the configured AI model."""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    if not response.text:
        raise RuntimeError(
            "AI model returned an empty response."
        )

    return response.text.strip()