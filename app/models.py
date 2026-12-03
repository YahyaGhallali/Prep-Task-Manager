import uuid
from db import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import ForeignKey


class TaskModel(Base):
    __tablename__ = "tasks"
    id: Mapped[str] = mapped_column(
        default_factory=lambda: str(uuid.uuid4()), primary_key=True
    )
    title: Mapped[str] = mapped_column(default=None)
    description: Mapped[str] = mapped_column(default=None)
    check: Mapped[bool] = mapped_column(default=False)

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))


class UserModel(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(
        default_factory=lambda: str(uuid.uuid4()), primary_key=True
    )
    name: Mapped[str] = mapped_column(default=None)
