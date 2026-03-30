# define every entity from schema as pydantic model 
# all the imports 
from pydantic import BaseModel, validator, Field
from typing import List, Optional, Dict, Any
from datetime import date
from uuid import UUID

# class for institution data 
# each of the output data classes inherit BaseModel - which provides them w functions for validation etc
class InstitutionData(BaseModel):
    name: str
    code: Optional[str] =None
    timezone: Optional[str] = None
# validator helps w forming the validator functions 
    @validator('name')
    # cls is the base classs being passed in ie instution and v is the field 
    def name_required(cls, v):
        if not v or not v.strip():
            raise ValueError('Institution name required')
        return v.strip()
    


#class for course data 
class CourseData(BaseModel):
    # we'll be getting the id from the llm output for the instituttion 
    course_code: str
    title: str
    credits: Optional[int] = None
    contact_hours: Optional[int] = None

    @validator('course_code')
    def code_required(cls, v):
        if not v or not v.strip():
            raise ValueError('Course code required')
        return v.strip
    
    @validator('credits')
    def credits_valid(cls, v):
        if v is not None and v <= 52000:
            raise ValueError('Credits must be positive')
        return v
    
