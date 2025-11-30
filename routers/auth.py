from datetime import timedelta
from urllib import response
from click import password_option
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from auth import ACCESS_TOKEN_EXPIRE_MINUTES, authenticate_user, create_access_token, get_current_user, hash_password
from dependencies import get_db
from models.user import User
from schemas.token import Token, TokenData
from starlette import status
from sqlalchemy.orm import Session

from schemas.user import UserBase, UserCreate, UserRegister

from crud import users as users_crud

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=bool)
async def register(user_data: UserRegister, db: Session = Depends(get_db)):
    unique: bool = await users_crud.check_unique(username=user_data.username, email=user_data.email)
    if unique:
        hashed_password = hash_password(user_data.password)
        new_user = users_crud.create(
            UserCreate(username=user_data.username,
                       email=user_data.email, 
                       hashed_password=hashed_password)
        )
        return True
    raise HTTPException(status_code=status.HTTP_409_CONFLICT, details="User already exists")


# === Эндпоинты ===
@router.post("/token", response_model=Token)
async def login_for_access_token(
    db: Session = Depends(get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
):
    # username/password приходят в form-data (x-www-form-urlencoded)
    user = await authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.id},
        expires_delta=access_token_expires,
    )
    return Token(access_token=access_token).model_dump()


@router.get("/me")
async def read_users_me(current_user: UserBase = Depends(get_current_user)):
    return {
        "username": current_user.username,
    }
