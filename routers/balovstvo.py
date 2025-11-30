from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies import get_db
from schemas.book import BookCreate, BookOut, BookUpdate
from services import books as book_service

router = APIRouter(prefix="/pipipupu", tags=["bebebe"])


@router.get("/", response_model=list[BookOut])
def list_books(db: Session = Depends(get_db)) -> list[BookOut]:
    """Return all books."""
    return book_service.list_books(db)


@router.get("/{book_id}", response_model=BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)) -> BookOut:
    """Return one book or 404 if it does not exist."""
    return book_service.get_book_or_404(db, book_id)


@router.post("/", response_model=BookOut, status_code=status.HTTP_201_CREATED)
def create_book(book_in: BookCreate, db: Session = Depends(get_db)) -> BookOut:
    """Create a new book."""
    return book_service.create_book(db, book_in)


@router.put("/{book_id}", response_model=BookOut)
def update_book(book_id: int, book_in: BookUpdate, db: Session = Depends(get_db)) -> BookOut:
    """Update book fields."""
    return book_service.update_book(db, book_id, book_in)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a book."""
    book_service.delete_book(db, book_id)
