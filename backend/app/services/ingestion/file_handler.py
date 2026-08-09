from pathlib import Path

from fastapi import HTTPException, UploadFile


UPLOAD_DIR = Path("data/uploads")

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
}


def validate_file(file: UploadFile) -> str:
    """Validate the uploaded file and return its extension."""

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file was provided.",
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Only PDF and DOCX files are allowed.",
        )

    return extension


async def save_file(file: UploadFile) -> Path:
    """Save the uploaded file and return its path."""

    extension = validate_file(file)

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_path = UPLOAD_DIR / file.filename

    content = await file.read()

    file_path.write_bytes(content)

    return file_path