from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.retrieval.query_parser import parse_query
from app.services.retrieval.search_service import search_entities


router = APIRouter(
    prefix="/api/assistant",
    tags=["Assistant"],
)


class AssistantQuery(BaseModel):
    query: str


@router.post("/")
def assistant_query(
    request: AssistantQuery,
    db: Session = Depends(get_db),
):
    parsed_query = parse_query(request.query)

    results = search_entities(
        db,
        parsed_query,
    )

    if not results:
        return {
            "query": request.query,
            "response": (
                "I couldn't find anything matching your query "
                "in your MyJourney data."
            ),
            "results": [],
        }

    if len(results) == 1:
        result = results[0]

        response = (
            f"I found 1 {result['entity_type']}: "
            f"{result['title']}."
        )

    else:
        response = (
            f"I found {len(results)} "
            f"{results[0]['entity_type']}s in your journey."
        )

    return {
        "query": request.query,
        "response": response,
        "results": results,
    }