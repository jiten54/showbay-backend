
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import SessionLocal, Base, engine
from ..models.task import Task
from ..schemas.task import TaskCreate, TaskOut
from ..services.nlp import summarize
Base.metadata.create_all(bind=engine)
router=APIRouter()
def get_db():
    db=SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/tasks", response_model=TaskOut, status_code=201)
async def create(task:TaskCreate, db:Session=Depends(get_db)):
    summary=await summarize(task.description)
    t=Task(title=task.title, description=task.description, ai_summary=summary)
    db.add(t); db.commit(); db.refresh(t)
    return t

@router.get("/tasks/{id}", response_model=TaskOut)
def get_task(id:str, db:Session=Depends(get_db)):
    t=db.get(Task,id)
    if not t: raise HTTPException(404)
    return t

@router.put("/tasks/{id}", response_model=TaskOut)
async def update(id:str, task:TaskCreate, db:Session=Depends(get_db)):
    t=db.get(Task,id)
    if not t: raise HTTPException(404)
    t.title=task.title; t.description=task.description; t.ai_summary=await summarize(task.description)
    db.commit(); db.refresh(t)
    return t

@router.delete("/tasks/{id}", status_code=204)
def delete(id:str, db:Session=Depends(get_db)):
    t=db.get(Task,id)
    if not t: raise HTTPException(404)
    db.delete(t); db.commit()
