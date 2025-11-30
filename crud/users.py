
from sqlalchemy.orm import Session

from models import user
from models.user import *

from models.user import User
from schemas.user import UserBase, UserInDB, UserCreate, UserUpdate


def get_list(db: Session) -> list[User]:
    return db.query(User).order_by(User.id).all()


def get_one(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)

def get_by_username(db: Session, username: str) -> User | None:
    return db.query(User).where(User.username==username).all()

def check_unique(db: Session, username: str, email:str):
    usernames = db.query(User).where(User.username==username).all()
    emails  = db.query(User).where(User.email==email).all()
    if usernames==[] and emails==[]:
        return True
    else:
        return False
    

def create(db: Session, user_in: UserCreate) -> User:
    user = User(**user_in.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update(db: Session, user: User, user_in: UserUpdate) -> User:
    data = user_in.model_dump(exclude_unset=True)
    for field, value in data.items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user


def delete(db: Session, user: User) -> None:
    db.delete(user)
    db.commit()
