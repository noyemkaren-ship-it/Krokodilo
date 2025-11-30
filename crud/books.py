from sqlalchemy.orm import Session

from models.book import Book
from schemas.book import BookCreate, BookUpdate


def get_list(db: Session) -> list[Book]:
    return db.query(Book).order_by(Book.id).all()


def get_one(db: Session, book_id: int) -> Book | None:
    return db.get(Book, book_id)


def create(db: Session, book_in: BookCreate) -> Book:
    book = Book(**book_in.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def update(db: Session, book: Book, book_in: BookUpdate) -> Book:
    data = book_in.model_dump(exclude_unset=True)
    for field, value in data.items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


def delete(db: Session, book: Book) -> None:
    db.delete(book)
    db.commit()
