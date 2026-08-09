from pathlib import Path

from fastapi import APIRouter


router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"],
)


UPLOAD_DIR = Path("data/uploads")


@router.get("/")
def get_documents():
    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    documents = []

    for file_path in UPLOAD_DIR.iterdir():
        if file_path.is_file():
            documents.append(
                {
                    "filename": file_path.name,
                    "file_type": file_path.suffix.lower(),
                }
            )

    return {
        "count": len(documents),
        "documents": documents,
    }