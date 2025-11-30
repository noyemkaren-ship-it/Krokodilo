import os
from tempfile import template
from fastapi import APIRouter, Request
from fastapi.params import Depends
from fastapi.staticfiles import StaticFiles

from schemas.item import ItemOut
from services import items as item_service
from database import init_db

from dependencies import get_db
from routers import books_router, categories_router, items_router, balovstvo_router

from fastapi.responses import HTMLResponse

from fastapi.templating import Jinja2Templates
from fastapi.templating import Jinja2Templates

from services import books as books_service


router = APIRouter(prefix="/front", tags=["Фронт"])

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), '../templates')
templates = Jinja2Templates(directory=TEMPLATE_DIR)

@router.get("/", response_class=HTMLResponse)
async def root(request: Request):
    context_data = {
        'title': 'Главная',
        'message': 'Добро пожаловать в наше приложение!',
    }
    return templates.TemplateResponse('index.html', {'request': request, **context_data})



@router.get("/map", response_class=HTMLResponse)
async def root(request: Request):
    context_data = {
        'title': 'Главная',
        'message': 'Добро пожаловать в наше приложение!',
    }
    return templates.TemplateResponse('map.html', {'request': request, **context_data})



@router.get("/categories/{category_id}", response_class=HTMLResponse)
async def about(request: Request, category_id: int, db = Depends(get_db)):

    items = item_service.get_by_category_id(db, category_id)
    print(items)
    return templates.TemplateResponse("categories.html", {"request": request, "items": items})

@router.get("/about.html", response_class=HTMLResponse)
async def about(request: Request, db = Depends(get_db)):
    """
    Страница с информацией о проекте.
    """
    items = item_service.list_items(db)
    print(items)
    return templates.TemplateResponse("about.html", {"request": request, "items": items})


@router.get("/bis.html", response_class=HTMLResponse)
async def root(request: Request):
    context_data = {
        'title': 'Второстепенная',
        'message': 'Добро пожаловать в наше приложение!',
    }
    return templates.TemplateResponse('bis.html', {'request': request, **context_data})


@router.get("/kan", response_class=HTMLResponse)
async def kan(request: Request, db = Depends(get_db)):
    """
    Страница с информацией о проекте.
    """
    books = books_service.list_books(db)
    return templates.TemplateResponse("about.html", {"request": request, "items": books})



@router.get("/poderjka.html", response_class=HTMLResponse)
async def poderjka(request: Request, db = Depends(get_db)):
    """
    Страница с информацией о проекте.
    """
    return templates.TemplateResponse("poderjka.html", {"request": request})