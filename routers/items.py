from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies import get_db
from schemas.item import ItemCreate, ItemOut, ItemUpdate
from services import items as item_service

router = APIRouter(prefix="/items", tags=["Items"])


@router.get("/", response_model=list[ItemOut])
def list_items(db: Session = Depends(get_db)) -> list[ItemOut]:
    """Return all items."""
    return item_service.list_items(db)


@router.get("/{item_id}", response_model=ItemOut)
def get_item(item_id: int, db: Session = Depends(get_db)) -> ItemOut:
    """Return one item or 404 if it does not exist."""
    return item_service.get_item_or_404(db, item_id)


@router.post("/", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
def create_item(item_in: ItemCreate, db: Session = Depends(get_db)) -> ItemOut:
    """Create a new item."""
    return item_service.create_item(db, item_in)


@router.put("/{item_id}", response_model=ItemOut)
def update_item(item_id: int, item_in: ItemUpdate, db: Session = Depends(get_db)) -> ItemOut:
    """Update item fields."""
    return item_service.update_item(db, item_id, item_in)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)) -> None:
    """Delete an item."""
    item_service.delete_item(db, item_id)
