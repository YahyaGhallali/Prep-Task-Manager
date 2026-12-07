from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

# from app.auth import get_current_user
from app.security import create_access_token, get_current_user
from app.db import get_db, Base, engine
from app.schemas import LoginRequest, RegisterRequest, TaskRequest, TaskResponse
from app.models import Task, User
from app.routers.task import router as task_router
from app.routers.admin import router as admin_router
from app.routers.auth import router as auth_router
from app.routers.health import router as health_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router=task_router)
app.include_router(router=admin_router)
app.include_router(router=auth_router)
app.include_router(router=health_router)
