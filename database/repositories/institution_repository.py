from uuid import UUID
from sqlalchemy.orm import Session
from typing import List, Optional
from database.sqlalchemy.models import Institution
from .base_repository import BaseRepository
from sqlalchemy import func
from database.sqlalchemy.models import Course

# inherits base class and filters like find by name, get course count 

class InstitutionRepository(BaseRepository[Institution]):
    def __init__(self, session: Session):
        super().__init__(session, Institution)

# returns the whole class 
    def get_by_name(self, name: str) -> Optional[Institution]:
        return self.session.query(Institution).filter(
            Institution.name.ilike(f"%{name}%")
        ).first()
    
    def list_all_with_course_count(self) -> List[dict]:
        
        
        return self.session.query(
            Institution.id,
            Institution.name,
            func.count(Course.id).label('course_count')
        ).outerjoin(Course).group_by(Institution.id).all()