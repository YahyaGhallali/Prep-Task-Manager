from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

# from app.auth import get_current_user
from app.auth import create_access_token, get_current_user
from app.db import get_db, Base, engine
from app.schemas import LoginRequest, RegisterRequest
from app.models import User

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/me")
def get_me(user: User = Depends(get_current_user)):
    return user


@app.get("/health", status_code=200)
def get_health():
    return {"status": "healthy"}


@app.post("/login", status_code=200)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    stmt = select(User).where(User.name == form.username)
    user = db.scalar(stmt)
    if user is None or user.password != form.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = create_access_token(data={"name": form.username})
    return {"access_token": access_token}


@app.post("/register", status_code=201)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    stmt = select(User).where(User.name == payload.name)
    existing_user = db.scalar(stmt)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    user = User(**payload.model_dump())
    db.add(user)
    db.commit()
    return {"message": "User registered successfully"}


@app.get("/admin/users", status_code=200)
def get_users(db: Session = Depends(get_db)):
    stmt = select(User)
    return db.scalars(stmt).all()

@app.get("/admin/users/{user_id}", status_code=200)
def get_user(user_id: str, db: Session = Depends(get_db)):
    stmt = select(User).where(User.id == user_id)
    user = db.scalar(stmt)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def create_task()