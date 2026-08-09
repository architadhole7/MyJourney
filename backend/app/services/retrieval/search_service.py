from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.certificate import Certificate
from app.models.internship import Internship
from app.models.project import Project
from app.models.skill import Skill
from app.services.retrieval.query_parser import ParsedQuery


def search_entities(
    db: Session,
    parsed_query: ParsedQuery,
) -> list[dict]:
    """
    Search MyJourney entities based on a parsed query.
    """

    results = []

    if parsed_query.entity_type == "certificate":
        query = db.query(Certificate)

        if parsed_query.keyword:
            keyword = f"%{parsed_query.keyword}%"

            query = query.filter(
                or_(
                    Certificate.name.ilike(keyword),
                    Certificate.issuer.ilike(keyword),
                )
            )

        certificates = query.all()

        for certificate in certificates:
            results.append(
                {
                    "id": certificate.id,
                    "entity_type": "certificate",
                    "title": certificate.name,
                    "description": certificate.issuer,
                }
            )

    elif parsed_query.entity_type == "project":
        query = db.query(Project)

        if parsed_query.keyword:
            keyword = f"%{parsed_query.keyword}%"

            query = query.filter(
                Project.title.ilike(keyword)
                | Project.description.ilike(keyword)
            )

        projects = query.all()

        for project in projects:
            results.append(
                {
                    "id": project.id,
                    "entity_type": "project",
                    "title": project.title,
                    "description": project.description,
                }
            )

    elif parsed_query.entity_type == "internship":
        query = db.query(Internship)

        if parsed_query.keyword:
            keyword = f"%{parsed_query.keyword}%"

            query = query.filter(
                Internship.organization.ilike(keyword)
                | Internship.role.ilike(keyword)
                | Internship.description.ilike(keyword)
            )

        internships = query.all()

        for internship in internships:
            results.append(
                {
                    "id": internship.id,
                    "entity_type": "internship",
                    "title": internship.organization,
                    "description": internship.role,
                }
            )

    elif parsed_query.entity_type == "skill":
        query = db.query(Skill)

        if parsed_query.keyword:
            keyword = f"%{parsed_query.keyword}%"

            query = query.filter(
                Skill.name.ilike(keyword)
            )

        skills = query.all()

        for skill in skills:
            results.append(
                {
                    "id": skill.id,
                    "entity_type": "skill",
                    "title": skill.name,
                    "description": None,
                }
            )

    return results