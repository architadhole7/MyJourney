from sqlalchemy.orm import Session

from app.models.certificate import Certificate
from app.models.document import Document
from app.models.internship import Internship
from app.models.project import Project


def get_timeline(db: Session) -> list[dict]:
    """
    Build a chronological journey from stored entities.
    """

    events = []

    certificates = db.query(Certificate).all()

    for certificate in certificates:
        events.append(
            {
                "type": "certificate",
                "title": certificate.name,
                "organization": certificate.issuer,
                "date": certificate.issue_date,
                "source_document_id": certificate.source_document_id,
            }
        )

    internships = db.query(Internship).all()

    for internship in internships:
        if internship.start_date:
            events.append(
                {
                    "type": "internship",
                    "title": internship.role or "Internship",
                    "organization": internship.organization,
                    "date": internship.start_date,
                    "source_document_id": internship.source_document_id,
                }
            )

    projects = db.query(Project).all()

    for project in projects:
        events.append(
            {
                "type": "project",
                "title": project.title,
                "organization": None,
                "date": None,
                "source_document_id": project.source_document_id,
            }
        )

    events.sort(
        key=lambda event: (
            event["date"] is None,
            event["date"] or "",
        )
    )

    return events