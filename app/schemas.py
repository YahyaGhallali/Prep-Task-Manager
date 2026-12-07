from pydantic import BaseModel


class LoginRequest(BaseModel):
    name: str
    password: str


class RegisterRequest(BaseModel):
    name: str
    age: int
    password: str


class TaskRequest(BaseModel):
    id: str
    user_id: str
    name: str


class TaskResponse(BaseModel):
    id: str
    user_id: str
    name: str
