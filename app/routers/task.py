from sqlalchemy import select
from sqlalchemy.orm import Session

from fastapi import Depends
from fastapi.routing import APIRouter

from app.security import get_current_user
from app.db import get_db
from app.models import Task, User
from app.schemas import TaskRequest, TaskResponse

router = APIRouter(prefix="/task", tags=["Task"])


@router.post("", status_code=201)
def create_task(
    payload: TaskRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    task = Task(name=payload.name, user_id=user.id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return TaskResponse(name=task.name, id=task.id)


@router.get("", status_code=200)
def get_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    stmt = select(Task).where(Task.user_id == user.id)
    return db.scalars(stmt).all()
