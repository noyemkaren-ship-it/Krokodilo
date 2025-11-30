from fastapi import HTTPException
from sqlalchemy.orm import Session

from crud import categories as category_crud
from models.category import Category
from schemas.category import CategoryCreate, CategoryUpdate



def list_categories(db: Session) -> list[Category]:
    return category_crud.get_list(db)


def get_category_or_404(db: Session, category_id: int) -> Category:
    category = category_crud.get_one(db, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


def create_category(db: Session, category_in: CategoryCreate) -> Category:
    return category_crud.create(db, category_in)


def update_category(db: Session, category_id: int, category_in: CategoryUpdate) -> Category:
    category = get_category_or_404(db, category_id) 
    return category_crud.update(db, category, category_in)


def delete_category(db: Session, category_id: int) -> None:
    category = get_category_or_404(db, category_id)
    category_crud.delete(db, category)
