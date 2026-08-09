from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DocumentBase(BaseModel):
    filename: str
    file_type: str
    category: str | None = None


class DocumentResponse(DocumentBase):
    id: int
    file_path: str
    uploaded_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )