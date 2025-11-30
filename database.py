from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import Base  # noqa: F401 - imports register models

DATABASE_URL = "sqlite:///db.sqlite"

engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def init_db() -> None:
    """Create all tables if they do not exist yet."""
    # Import models to ensure they are registered with SQLAlchemy metadata.
    from models import Book, Category, Item, User  # noqa: F401

    Base.metadata.create_all(bind=engine)
