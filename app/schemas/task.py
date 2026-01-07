
from pydantic import BaseModel
class TaskCreate(BaseModel):
    title:str
    description:str
class TaskOut(TaskCreate):
    id:str
    ai_summary:str
