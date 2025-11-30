from schemas.category import CategoryCreate, CategoryUpdate
from sqlalchemy.orm import Session

from models.category import *

from models.category import Category
from schemas.book import BookCreate, BookUpdate


def get_list(db: Session) -> list[Category]:
    return db.query(Category).order_by(Category.id).all()


def get_one(db: Session, category_id: int) -> Category | None:
    return db.get(Category, category_id)


def create(db: Session, category_in: CategoryCreate) -> Category:
    category = Category(**category_in.model_dump())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update(db: Session, category: Category, category_in: CategoryUpdate) -> Category:
    data = category_in.model_dump(exclude_unset=True)
    for field, value in data.items():
        setattr(category, field, value)
    db.commit()
    db.refresh(category)
    return category


def delete(db: Session, category: Category) -> None:
    db.delete(category)
    db.commit()
