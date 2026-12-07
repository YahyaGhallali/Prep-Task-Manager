from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import User


def get_by_id(db: Session, user_id: str) -> Optional[User]:
    return db.get(User, user_id)


def get_by_name(db: Session, name: str) -> Optional[User]:
    stmt = select(User).where(User.name == name)
    return db.scalar(stmt)


def list_all(db: Session) -> list[User]:
    stmt = select(User)
    return list(db.scalars(stmt).all())


def create(db: Session, *, name: str, age: int, hashed_password: str) -> User:
    user = User(name=name, age=age, password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
