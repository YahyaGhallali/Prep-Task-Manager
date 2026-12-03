from pydantic import BaseModel, Field


class Task(BaseModel):
    id: str
    title: str
    description: str
    check: bool
    user_id: str


class TaskRequest(BaseModel):
    title: str
    description: str


class TaskResponse(BaseModel):
    id: str
    title: str
    description: str
    check: bool


class User(BaseModel):
    id:str
    name: str