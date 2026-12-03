from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Task Manager")


class HealthCheck(BaseModel):
    status: str
    name: str
    description: str


@app.get("/health", response_model=HealthCheck)
def check_health():
    return HealthCheck(
        status="ok", name="Task Manager", description="FastAPI App for task management"
    )
