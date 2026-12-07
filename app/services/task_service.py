from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import Task, User
from app.repositories import task_repo
from app.schemas import TaskRequest, TaskUpdate


def create_task(db: Session, user: User, payload: TaskRequest) -> Task:
    return task_repo.create(db, name=payload.name, user_id=user.id)


def list_user_tasks(db: Session, user: User) -> list[Task]:
    return task_repo.list_by_user(db, user.id)


def get_user_task(db: Session, user: User, task_id: str) -> Task:
    task = task_repo.get_by_id_and_user(db, task_id, user.id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    return task


def update_user_task(
    db: Session, user: User, task_id: str, payload: TaskUpdate
) -> Task:
    task = get_user_task(db, user, task_id)
    updates = payload.model_dump(exclude_unset=True)
    return task_repo.update(db, task, updates)


def delete_user_task(db: Session, user: User, task_id: str) -> None:
    task = get_user_task(db, user, task_id)
    task_repo.delete(db, task)
