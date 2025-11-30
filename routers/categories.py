from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies import get_db
from schemas.category import CategoryCreate, CategoryOut, CategoryUpdate
from services import categories as category_service

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("/", response_model=list[CategoryOut])
def list_categories(db: Session = Depends(get_db)) -> list[CategoryOut]:
    """Return all categories."""
    return category_service.list_categories(db)


@router.get("/{category_id}", response_model=CategoryOut)
def get_category(category_id: int, db: Session = Depends(get_db)) -> CategoryOut:
    """Return one category or 404 if it does not exist."""
    return category_service.get_category_or_404(db, category_id)


@router.post("/", response_model=CategoryOut, status_code=status.HTTP_201_CREATED)
def create_category(category_in: CategoryCreate, db: Session = Depends(get_db)) -> CategoryOut:
    """Create a new category."""
    return category_service.create_category(db, category_in)


@router.put("/{category_id}", response_model=CategoryOut)
def update_category(
    category_id: int,
    category_in: CategoryUpdate,
    db: Session = Depends(get_db),
) -> CategoryOut:
    """Update category fields."""
    return category_service.update_category(db, category_id, category_in)


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a category."""
    category_service.delete_category(db, category_id)
