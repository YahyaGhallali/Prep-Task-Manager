from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import Task, User
from app.repositories import task_repo, user_repo


def list_users(db: Session) -> list[User]:
    return user_repo.list_all(db)


def get_user(db: Session, user_id: str) -> User:
    user = user_repo.get_by_id(db, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return user


def list_all_tasks(db: Session) -> list[Task]:
    return task_repo.list_all(db)
