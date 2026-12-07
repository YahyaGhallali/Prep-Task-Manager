from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.core.dependencies import get_current_user
from app.models import User
from app.schemas import TaskRequest, TaskResponse, TaskUpdate
from app.services import task_service

router = APIRouter(prefix="/task", tags=["Task"])


@router.post("", status_code=201, response_model=TaskResponse)
def create_task(
    payload: TaskRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return task_service.create_task(db, user, payload)


@router.get("", status_code=200, response_model=list[TaskResponse])
def get_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return task_service.list_user_tasks(db, user)


@router.get("/{task_id}", status_code=200, response_model=TaskResponse)
def get_task(
    task_id: str,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return task_service.get_user_task(db, user, task_id)


@router.patch("/{task_id}", status_code=200, response_model=TaskResponse)
def update_task(
    task_id: str,
    payload: TaskUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return task_service.update_user_task(db, user, task_id, payload)


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: str,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    task_service.delete_user_task(db, user, task_id)
    return None
