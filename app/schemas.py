from pydantic import BaseModel, Field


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


class TaskResponse(BaseModel):
    name: str = Field(
        ..., alias="name", description="The name of the task", examples=["Task 1"]
    )
    id: str = Field(
        ...,
        alias="id",
        description="The ID of the task",
        examples=["123e4567-e89b-12d3-a456-426614174000"],
    )
