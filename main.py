from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import dataset
import random
import os
from typing import Optional

# Создаем приложение
app = FastAPI(title="Random Images API")

# Подключаем шаблоны и статику
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Подключаемся к базе данных SQLite
db = dataset.connect('sqlite:///images.db')

# Таблица для изображений
images_table = db['images']


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Главная страница"""
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "message": "Random Images Gallery"
        }
    )


@app.get("/api/random")
async def get_random_image():
    """Получить случайное изображение из БД"""
    # Получаем все ID из таблицы
    all_ids = [row['id'] for row in images_table]

    if not all_ids:
        raise HTTPException(status_code=404, detail="Нет изображений в базе")

    # Выбираем случайный ID
    random_id = random.choice(all_ids)

    # Получаем изображение по ID
    image = images_table.find_one(id=random_id)

    return {
        "id": image['id'],
        "img": image['img'],
        "title": image.get('title', ''),
        "description": image.get('description', '')
    }


@app.get("/api/random/{count}")
async def get_random_images(count: int):
    """Получить несколько случайных изображений"""
    if count > 50:
        raise HTTPException(status_code=400, detail="Максимум 50 изображений")

    all_ids = [row['id'] for row in images_table]

    if not all_ids:
        raise HTTPException(status_code=404, detail="Нет изображений в базе")

    # Выбираем случайные ID (без повторений)
    selected_ids = random.sample(all_ids, min(count, len(all_ids)))

    images = []
    for id in selected_ids:
        img = images_table.find_one(id=id)
        images.append({
            "id": img['id'],
            "img": img['img'],
            "title": img.get('title', '')
        })

    return {"images": images}


@app.get("/api/images")
async def get_all_images(limit: int = 100, offset: int = 0):
    """Получить все изображения с пагинацией"""
    images = list(images_table.find(order_by='id', _limit=limit, _offset=offset))
    return {
        "total": len(images_table),
        "images": images
    }


@app.get("/api/images/{image_id}")
async def get_image_by_id(image_id: int):
    """Получить изображение по ID"""
    image = images_table.find_one(id=image_id)
    if not image:
        raise HTTPException(status_code=404, detail="Изображение не найдено")
    return image


@app.post("/api/images/add")
async def add_image(img: str, title: str = "", description: str = ""):
    """Добавить новое изображение"""
    # Проверяем максимальный ID
    max_id = db.query("SELECT MAX(id) as max_id FROM images")[0]['max_id'] or 0
    new_id = max_id + 1

    data = {
        "id": new_id,
        "img": img,
        "title": title,
        "description": description,
        "created_at": dataset.datetime.now()
    }

    images_table.insert(data)
    return {"message": "Image added", "id": new_id}


@app.post("/api/images/bulk_add")
async def add_multiple_images(images: list):
    """Добавить несколько изображений"""
    # Получаем текущий максимальный ID
    max_id = db.query("SELECT MAX(id) as max_id FROM images")[0]['max_id'] or 0

    for i, img_data in enumerate(images):
        img_data['id'] = max_id + i + 1
        if 'created_at' not in img_data:
            img_data['created_at'] = dataset.datetime.now()
        images_table.insert(img_data)

    return {"message": f"Added {len(images)} images"}


@app.delete("/api/images/{image_id}")
async def delete_image(image_id: int):
    """Удалить изображение"""
    result = images_table.delete(id=image_id)
    if result:
        return {"message": "Image deleted"}
    raise HTTPException(status_code=404, detail="Image not found")


@app.get("/api/stats")
async def get_stats():
    """Статистика базы данных"""
    total = len(images_table)
    return {
        "total_images": total,
        "table_info": db.tables
    }


# ----- Функция инициализации базы данных -----
def init_database():
    """Заполняем базу тестовыми данными если пусто"""
    if len(images_table) == 0:
        print("Добавляем тестовые изображения...")
        test_images = [
            {
                "img": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600",
                "title": "Горы",
                "description": "Красивый горный пейзаж"
            },
            {
                "img": "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=600",
                "title": "Поле",
                "description": "Цветущее поле"
            },
            {
                "img": "https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=600",
                "title": "Лес",
                "description": "Туманный лес"
            },
            {
                "img": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=600",
                "title": "Водопад",
                "description": "Горный водопад"
            },
            {
                "img": "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=600",
                "title": "Озеро",
                "description": "Озеро в горах"
            },
            {
                "img": "https://images.unsplash.com/photo-1472214103451-9374bd1c798e?w=600",
                "title": "Закат",
                "description": "Закат на море"
            },
            {
                "img": "https://images.unsplash.com/photo-1426604966840-d7adacdabae3?w=600",
                "title": "Пустыня",
                "description": "Песчаные дюны"
            },
            {
                "img": "https://images.unsplash.com/photo-1440342359743-84fcb8c21f21?w=600",
                "title": "Северное сияние",
                "description": "Аврора"
            }
        ]

        for img in test_images:
            images_table.insert(img)
        print("✅ Тестовые изображения добавлены!")


# Запускаем инициализацию при старте
@app.on_event("startup")
async def startup_event():
    init_database()


# Запуск сервера
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)