from pathlib import Path


from app.services.ingestion.pdf_parser import (
    extract_text_from_pdf,
)


def extract_document_text(file_path: Path) -> str:
    """Extract text from a supported document."""

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    if extension == ".docx":
        return extract_text_from_docx(file_path)

    raise ValueError(
        f"Unsupported document type: {extension}"
    )


def extract_text_from_docx(file_path: Path) -> str:
    """Extract text from a DOCX document."""

    from docx import Document

    document = Document(str(file_path))

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs).strip()