from routers.books import router as books_router
from routers.categories import router as categories_router
from routers.items import router as items_router
from routers.balovstvo import router as balovstvo_router
from routers.front import router as front_router
from routers.auth import router as auth_router

__all__ = ["books_router", "categories_router", "items_router", "balovstvo_router", "front_router", "auth_router"]
