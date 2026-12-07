from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Task, User

router = APIRouter(prefix="/admin", tags=["Admin"])


def check_admin_user(user: User = Depends(get_db)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    return user


@router.get("/users", status_code=200)
def get_users(
    db: Session = Depends(get_db), admin_user: User = Depends(check_admin_user)
):
    stmt = select(User)
    return db.scalars(stmt).all()


@router.get("/users/{user_id}", status_code=200)
def get_user(
    user_id: str,
    db: Session = Depends(get_db),
    admin_user: User = Depends(check_admin_user),
):
    stmt = select(User).where(User.id == user_id)
    user = db.scalar(stmt)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/tasks", status_code=200)
def get_tasks(
    db: Session = Depends(get_db),
    admin_user: User = Depends(check_admin_user),
):
    stmt = select(Task)
    return db.scalars(stmt).all()
