from datetime import date

from sqlalchemy.orm import Session

from app.models.certificate import Certificate
from app.models.internship import Internship
from app.models.project import Project
from app.models.relationship import EntityRelationship
from app.models.skill import Skill


def create_relationship(
    db: Session,
    source_type: str,
    source_id: int,
    relationship_type: str,
    target_type: str,
    target_id: int,
) -> EntityRelationship:

    relationship = EntityRelationship(
        source_type=source_type,
        source_id=source_id,
        relationship_type=relationship_type,
        target_type=target_type,
        target_id=target_id,
    )

    db.add(relationship)

    return relationship


def get_relationships(
    db: Session,
    source_type: str,
    source_id: int,
) -> list[EntityRelationship]:

    return (
        db.query(EntityRelationship)
        .filter(
            EntityRelationship.source_type == source_type,
            EntityRelationship.source_id == source_id,
        )
        .all()
    )


def parse_date(value: str | None) -> date | None:
    if not value:
        return None

    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def save_extracted_entities(
    db: Session,
    category: str,
    data: dict,
    document_id: int,
):
    """
    Save AI-extracted information into the appropriate
    MyJourney tables and create supported relationships.
    """

    skills_created = 0
    projects_created = 0

    # -------------------------------------------------
    # SKILLS
    # -------------------------------------------------

    skill_objects = []

    skills = data.get("skills", [])

    for skill_name in skills:
        if not skill_name:
            continue

        skill = Skill(
            name=str(skill_name).strip(),
            source_document_id=document_id,
        )

        db.add(skill)
        db.flush()

        skill_objects.append(skill)
        skills_created += 1

    # -------------------------------------------------
    # CERTIFICATE
    # -------------------------------------------------

    if category == "certificate":

        certificate = Certificate(
            name=data.get("title") or "Untitled Certificate",
            issuer=data.get("organization") or None,
            issue_date=parse_date(data.get("issue_date")),
            source_document_id=document_id,
        )

        db.add(certificate)
        db.flush()

        for skill in skill_objects:
            create_relationship(
                db=db,
                source_type="certificate",
                source_id=certificate.id,
                relationship_type="demonstrates",
                target_type="skill",
                target_id=skill.id,
            )

    # -------------------------------------------------
    # PROJECT REPORT
    # -------------------------------------------------

    elif category == "project_report":

        project = Project(
            title=data.get("title") or "Untitled Project",
            description=data.get("description"),
            source_document_id=document_id,
        )

        db.add(project)
        db.flush()

        projects_created += 1

        for skill in skill_objects:
            create_relationship(
                db=db,
                source_type="project",
                source_id=project.id,
                relationship_type="uses_skill",
                target_type="skill",
                target_id=skill.id,
            )

    # -------------------------------------------------
    # INTERNSHIP LETTER
    # -------------------------------------------------

    elif category == "internship_letter":

        internship = Internship(
            organization=data.get("organization") or "Unknown Organization",
            role=data.get("role") or None,
            description=None,
            start_date=parse_date(data.get("start_date")),
            end_date=parse_date(data.get("end_date")),
            source_document_id=document_id,
        )

        db.add(internship)
        db.flush()

        for skill in skill_objects:
            create_relationship(
                db=db,
                source_type="internship",
                source_id=internship.id,
                relationship_type="uses_skill",
                target_type="skill",
                target_id=skill.id,
            )

    # -------------------------------------------------
    # RESUME
    # -------------------------------------------------

    elif category == "resume":

        for project_title in data.get("projects", []):

            if not project_title:
                continue

            project = Project(
                title=str(project_title).strip(),
                description=None,
                source_document_id=document_id,
            )

            db.add(project)
            db.flush()

            projects_created += 1

            for skill in skill_objects:
                create_relationship(
                    db=db,
                    source_type="project",
                    source_id=project.id,
                    relationship_type="uses_skill",
                    target_type="skill",
                    target_id=skill.id,
                )

    db.commit()

    return {
        "skills_created": skills_created,
        "projects_created": projects_created,
    }