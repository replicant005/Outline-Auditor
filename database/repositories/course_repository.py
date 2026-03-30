from uuid import UUID
from sqlalchemy.orm import Session
from typing import List, Optional
from database.sqlalchemy.models import Course, Institution
from .base_repository import BaseRepository


class CourseRepository(BaseRepository[Course]):
    def __init__(self, session: Session):
        super().__init__(session, Course)

    def get_by_code(self, institution_id: UUID, course_code: str) -> Optional[Course]:
        return self.session.query(Course).filter(
            Course.institution_id == institution_id,
            Course.course_code == course_code
        ).first()
    
    def get_courses_by_institution(self, institution_id: UUID) -> List[Course]:
        return self.session.query(Course).filter(
            Course.institution_id == institution_id
        ).all()
    def create_with_institution_check(self, institution_id: UUID, course_code: str, **kwargs):
        institution = self.session.query(Institution).filter(
            Institution.id == institution_id
        ).first()
        
        if not institution:
            raise ValueError(f"Institution {institution_id} not found")
        
        return self.create(
            institution_id=institution_id,
            course_code=course_code,
            **kwargs
        )