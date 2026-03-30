from uuid import UUID
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from database.sqlalchemy.models import CourseOutline, Course
from .base_repository import BaseRepository

class CourseOutlineRepository(BaseRepository[CourseOutline]):

    def __init__(self, session: Session):
        super().__init__(session, CourseOutline)

    def get_outlines_by_course(self, course_id: UUID) -> List[CourseOutline]:
        return self.session.query(CourseOutline).filter(
            CourseOutline.course_id == course_id
        ).all()
    
    def get_latest_outline_by_term(self, course_id: UUID, term: str, year: int) -> Optional[CourseOutline]:
        return self.session.query(CourseOutline).filter(
            CourseOutline.course_id == course_id,
            CourseOutline.term == term,
            CourseOutline.year == year
        ).first()
    
    def get_outlines_by_extraction_type(self, source_type: str) -> List[CourseOutline]:
  
        return self.session.query(CourseOutline).filter(
            CourseOutline.source_type == source_type
        ).all()