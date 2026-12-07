from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import User
from app.schemas import RegisterRequest
from app.security import create_access_token, get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", status_code=200)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    stmt = select(User).where(User.name == form.username)
    user = db.scalar(stmt)
    if user is None or user.password != form.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = create_access_token(data={"name": form.username})
    return {"access_token": access_token}


@router.post("/register", status_code=201)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    stmt = select(User).where(User.name == payload.name)
    existing_user = db.scalar(stmt)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    user = User(**payload.model_dump())
    User.role = "user"
    db.add(user)
    db.commit()
    return {"message": "User registered successfully"}


@router.get("/me")
def get_me(user: User = Depends(get_current_user)):
    return user
