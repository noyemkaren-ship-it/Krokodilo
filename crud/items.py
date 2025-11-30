from schemas.category import CategoryCreate, CategoryUpdate
from sqlalchemy.orm import Session

from models.item import *

from schemas.item import *


def get_by_category_id(db, category_id: int):
    return db.query(Item).where(Item.category_id == category_id).order_by(Item.id).all()

def get_list(db: Session) -> list[Item]:
    return db.query(Item).order_by(Item.id).all()


def get_one(db: Session, item_id: int) -> Item | None:
    return db.get(Item, item_id)


def create(db: Session, item_in: ItemCreate) -> Item:
    item = Item(**item_in.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Item, item_in: ItemUpdate) -> Item:
    data = item_in.model_dump(exclude_unset=True)
    for field, value in data.items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Item) -> None:
    db.delete(item)
    db.commit()