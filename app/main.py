from fastapi import FastAPI

from app.core.db import Base, engine
from app.routers.admin import router as admin_router
from app.routers.auth import router as auth_router
from app.routers.health import router as health_router
from app.routers.task import router as task_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router=task_router)
app.include_router(router=admin_router)
app.include_router(router=auth_router)
app.include_router(router=health_router)
