from pydantic import BaseModel, ConfigDict


class SkillBase(BaseModel):
    name: str


class SkillResponse(SkillBase):
    id: int
    source_document_id: int | None = None

    model_config = ConfigDict(
        from_attributes=True,
    )