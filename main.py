from tempfile import template
from fastapi import APIRouter, FastAPI, Request
from fastapi.params import Depends
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from models import category
import routers
from routers.categories import list_categories
from schemas.item import ItemOut
from services import items as item_service
from database import init_db

from dependencies import get_db
from routers import books_router, categories_router, items_router, balovstvo_router, front_router, auth_router

from fastapi.responses import HTMLResponse

from fastapi.templating import Jinja2Templates

from krokodilo import bombordiro

from krokodilo.bombordiro import bombordiros

import os

from services.books import list_books

app = FastAPI(title="Simple Library API")

# Добавляем поддержку статических файлов
app.mount("/static", StaticFiles(directory="static"), name="static")

router = APIRouter()

@app.get("/example")
def example():
    return {"message": "Hello World"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
)



@app.on_event("startup")
def startup() -> None:
    """Ensure the database has all required tables."""
    init_db()


app.include_router(books_router)
app.include_router(items_router)
app.include_router(categories_router)
app.include_router(balovstvo_router)
app.include_router(front_router)
app.include_router(auth_router)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "API is running"}

