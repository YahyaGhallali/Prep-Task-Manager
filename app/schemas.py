from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    name: str = Field(
        ..., alias="name", description="The name of the user", examples=["John Doe"]
    )
    password: str = Field(
        ...,
        alias="password",
        description="The password of the user",
        examples=["password123"],
    )


class RegisterRequest(BaseModel):
    name: str = Field(
        ..., alias="name", description="The name of the user", examples=["John Doe"]
    )
    age: int = Field(..., alias="age", description="The age of the user", examples=[30])
    password: str = Field(
        ...,
        alias="password",
        description="The password of the user",
        examples=["password123"],
    )


class TaskRequest(BaseModel):
    name: str = Field(
        ..., alias="name", description="The name of the task", examples=["Task 1"]
    )


class TaskUpdate(BaseModel):
    name: Optional[str] = Field(
        default=None,
        alias="name",
        description="The updated name of the task",
        examples=["Updated Task 1"],
    )


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str = Field(
        ..., alias="name", description="The name of the task", examples=["Task 1"]
    )
    id: str = Field(
        ...,
        alias="id",
        description="The ID of the task",
        examples=["123e4567-e89b-12d3-a456-426614174000"],
    )


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    age: int
    role: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
