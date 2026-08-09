from app.database.base import Base
from app.database.connection import engine

from app.models.certificate import Certificate
from app.models.document import Document
from app.models.internship import Internship
from app.models.project import Project
from app.models.relationship import EntityRelationship
from app.models.skill import Skill


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database tables created successfully.")