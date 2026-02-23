from pydantic import BaseModel
class students(BaseModel):
    id:int
    name:str
    parent:str
    parent_no:str