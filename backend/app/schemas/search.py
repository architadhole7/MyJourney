from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str


class SearchResult(BaseModel):
    id: int
    entity_type: str
    title: str
    description: str | None = None


class SearchResponse(BaseModel):
    query: str
    results: list[SearchResult]