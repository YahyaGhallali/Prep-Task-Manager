from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Task


def create(db: Session, *, name: str, user_id: str) -> Task:
    task = Task(name=name, user_id=user_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def list_by_user(db: Session, user_id: str) -> list[Task]:
    stmt = select(Task).where(Task.user_id == user_id)
    return list(db.scalars(stmt).all())


def list_all(db: Session) -> list[Task]:
    stmt = select(Task)
    return list(db.scalars(stmt).all())


def get_by_id_and_user(db: Session, task_id: str, user_id: str) -> Optional[Task]:
    stmt = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    return db.scalar(stmt)


def update(db: Session, task: Task, updates: dict) -> Task:
    for field, value in updates.items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()
