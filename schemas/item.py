from typing import Optional

from pydantic import BaseModel, ConfigDict


class ItemBase(BaseModel):
    id: int
    title: str
    price: float


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    title: str | None = None
    price: Optional[float] = None


class ItemOut(ItemBase):
    img_url: str

    model_config = ConfigDict(from_attributes=True)
