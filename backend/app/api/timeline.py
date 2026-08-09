from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.timeline.timeline_service import get_timeline


router = APIRouter(
    prefix="/api/timeline",
    tags=["Timeline"],
)


@router.get("/")
def timeline(
    db: Session = Depends(get_db),
):
    return {
        "timeline": get_timeline(db),
    }