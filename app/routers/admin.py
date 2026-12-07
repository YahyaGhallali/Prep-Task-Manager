from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.core.dependencies import require_admin
from app.models import User
from app.schemas import TaskResponse, UserResponse
from app.services import admin_service

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/users", status_code=200, response_model=list[UserResponse])
def get_users(
    db: Session = Depends(get_db), admin_user: User = Depends(require_admin)
):
    return admin_service.list_users(db)


@router.get("/users/{user_id}", status_code=200, response_model=UserResponse)
def get_user(
    user_id: str,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin),
):
    return admin_service.get_user(db, user_id)


@router.get("/tasks", status_code=200, response_model=list[TaskResponse])
def get_tasks(
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin),
):
    return admin_service.list_all_tasks(db)
