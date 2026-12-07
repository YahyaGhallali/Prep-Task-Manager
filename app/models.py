from uuid import uuid4

from sqlalchemy import ForeignKey

from app.db import Base
from sqlalchemy.orm import Mapped, mapped_column


class User(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(default=lambda: str(uuid4()), primary_key=True)
    name: Mapped[str]
    age: Mapped[int]
    password: Mapped[str]
    role: Mapped[str] = mapped_column(default="user")


class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[str] = mapped_column(default=lambda: str(uuid4()), primary_key=True)
    name: Mapped[str]
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
