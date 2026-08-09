from pydantic import BaseModel, ConfigDict


class ProjectBase(BaseModel):
    title: str
    description: str | None = None


class ProjectResponse(ProjectBase):
    id: int
    source_document_id: int | None = None

    model_config = ConfigDict(
        from_attributes=True,
    )