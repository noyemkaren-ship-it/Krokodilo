from typing import Optional

from pydantic import BaseModel, ConfigDict

class UserBase(BaseModel):
    id: int 
    username: str 
    email: str 


class UserInDB(UserBase):
    hashed_password: str


class UserCreate(BaseModel):
    username: str
    email: str
    hashed_password: str

class UserRegister(BaseModel):
    username: str
    email: str
    password: str

class UserUpdate(BaseModel):
    username: str | None = None
    email: str | None = None
    hashed_password: str | None = None


