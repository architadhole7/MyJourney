from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.search import SearchResponse
from app.services.retrieval.query_parser import parse_query
from app.services.retrieval.search_service import search_entities


router = APIRouter(
    prefix="/api/search",
    tags=["Search"],
)


@router.get(
    "/",
    response_model=SearchResponse,
)
def search_documents(
    query: str = Query(
        ...,
        min_length=1,
        description="Natural-language search query.",
    ),
    db: Session = Depends(get_db),
):
    parsed_query = parse_query(query)

    results = search_entities(
        db,
        parsed_query,
    )

    return SearchResponse(
        query=query,
        results=results,
    )