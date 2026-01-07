
from sqlalchemy import Column,String,Text
from ..db.database import Base
import uuid
class Task(Base):
    __tablename__="tasks"
    id=Column(String, primary_key=True, default=lambda:str(uuid.uuid4()))
    title=Column(String, nullable=False)
    description=Column(Text, nullable=False)
    ai_summary=Column(Text)
