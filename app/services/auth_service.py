from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    get_password_hash,
    verify_password,
)
from app.repositories import user_repo
from app.schemas import RegisterRequest


def register_user(db: Session, payload: RegisterRequest) -> None:
    if user_repo.get_by_name(db, payload.name) is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists",
        )
    hashed_password = get_password_hash(payload.password)
    user_repo.create(
        db,
        name=payload.name,
        age=payload.age,
        hashed_password=hashed_password,
    )


def authenticate_user(db: Session, username: str, password: str) -> str:
    user = user_repo.get_by_name(db, username)
    if user is None or not verify_password(password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    return create_access_token(data={"sub": user.id})
