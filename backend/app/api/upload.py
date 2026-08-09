from fastapi import APIRouter, Depends, UploadFile
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.document import Document
from app.services.ai.classifier import classify_document
from app.services.ai.extractor import extract_document_data
from app.services.ingestion.document_parser import extract_document_text
from app.services.ingestion.file_handler import save_file
from app.services.relationships.relationship_service import (
    save_extracted_entities,
)


router = APIRouter(
    prefix="/api/upload",
    tags=["Upload"],
)


@router.post("/")
async def upload_document(
    file: UploadFile,
    db: Session = Depends(get_db),
):
    """
    Upload, extract, classify, extract structured data,
    and store entities.
    """

    # 1. Save original file
    file_path = await save_file(file)

    # 2. Extract text
    extracted_text = extract_document_text(file_path)

    # 3. Classify document
    category = classify_document(extracted_text)

    # 4. Extract structured information
    extracted_data = extract_document_data(extracted_text)

    # 5. Create document record
    document = Document(
        filename=file_path.name,
        file_type=file_path.suffix.lower(),
        file_path=str(file_path),
        extracted_text=extracted_text,
        category=category,
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    # 6. Save AI-extracted entities
    entity_result = save_extracted_entities(
        db=db,
        category=category,
        data=extracted_data,
        document_id=document.id,
    )

    return {
        "message": "Document processed successfully.",
        "document_id": document.id,
        "filename": document.filename,
        "file_type": document.file_type,
        "category": document.category,
        "text_length": len(extracted_text),
        "entities": entity_result,
    }