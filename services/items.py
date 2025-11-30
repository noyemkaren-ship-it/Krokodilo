from fastapi import HTTPException
from sqlalchemy.orm import Session

from crud import items as item_crud
from models.item import Item
from schemas.item import ItemCreate, ItemUpdate



def get_by_category_id(db, category_id: int):
    return item_crud.get_by_category_id(db, category_id)


def list_items(db: Session) -> list[Item]:
    return item_crud.get_list(db)


def get_item_or_404(db: Session, item_id: int) -> Item:
    item = item_crud.get_one(db, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


def create_item(db: Session, item_in: ItemCreate) -> Item:
    return item_crud.create(db, item_in)


def update_item(db: Session, item_id: int, item_in: ItemUpdate) -> Item:
    item = get_item_or_404(db, item_id) 
    return item_crud.update(db, item, item_in)


def delete_item(db: Session, item_id: int) -> None:
    item = get_item_or_404(db, item_id)
    item_crud.delete(db, item)
