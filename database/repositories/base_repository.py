# this is the base class which holds the CRUD options which we will be doing for all the tables - reduces code redundancy (DRY)
from uuid import UUID
# session basically manages the communicaton bw python and SQL 
from sqlalchemy.orm import Session
# type hints 
from typing import TypeVar, Generic, List, Optional

# generic type for any table 
T = TypeVar('T') 

class BaseRepository(Generic[T]):
    # constructor for the base class, which takes in the seesion and model class ie the table which will be passed
    def __init__(self, session: Session, model_class: type):
        self.session = session
        self.model_class = model_class


    # get a row based on it id if it exists
    def get_by_id(self, id:UUID) -> Optional[T]:
        # we query from the table that is passed in as model_class, filter is basically the WHERE clause asking to return the first row that comes up on searching w ID
        return self.session.query(self.model_class).filter(self.model_class.id ==id).first()


    # get all the records (based on passed limit) based on the table and return a list of records 
    def get_all(self, limit: int =100, offset: int =0 ) -> List[T]:
        return self.session.query(self.model_class).limit(limit).offset(offset).all()
    

    # create a record in the table 
    # kwargs is basically any amout of arguments
    def create(self, **kwargs) -> T:
        obj = self.model_class(**kwargs)
        self.session.add(obj)
        self.session.commit()
        return obj
    

    # update a record in the table
    def update(self, id: UUID, **kwargs) -> Optional[T]:
        obj = self.get_by_id(id)
        if not obj: 
            return None
        
        for key, value in kwargs.items():
            if hasattr(obj, key):
                setattr(obj, key, value)
            
        self.session.commit()
        return obj


    # delete a record and it will return a boolean
    def delete (self, id:UUID) -> bool:
        obj = self.get_by_id(id)
        if not obj:
            return False
        
        self.session.delete(obj)
        self.session.commit()
        return True