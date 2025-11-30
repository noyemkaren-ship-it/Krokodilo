from fastapi import HTTPException
from sqlalchemy.orm import Session

from crud import books as book_crud
from models.book import Book
from schemas.book import BookCreate, BookUpdate


def list_books(db: Session) -> list[Book]:
    return book_crud.get_list(db)


def get_book_or_404(db: Session, book_id: int) -> Book:
    book = book_crud.get_one(db, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


def create_book(db: Session, book_in: BookCreate) -> Book:
    return book_crud.create(db, book_in)


def update_book(db: Session, book_id: int, book_in: BookUpdate) -> Book:
    book = get_book_or_404(db, book_id)
    return book_crud.update(db, book, book_in)


def delete_book(db: Session, book_id: int) -> None:
    book = get_book_or_404(db, book_id)
    book_crud.delete(db, book)
