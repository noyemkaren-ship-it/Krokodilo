from datetime import datetime, timedelta, timezone
from typing import Optional

from click import password_option
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt # type: ignore
from passlib.context import CryptContext # type: ignore
from sqlalchemy.orm import Session

from schemas.token import Token, TokenData
from schemas.user import UserBase, UserInDB
from crud import users as users_crud
from database import get_db  # Добавь этот импорт для получения сессии БД

# === Настройки JWT ===
SECRET_KEY = "Volga-market-super-shop"  # СМЕНИ ДЛЯ РЕАЛЬНОГО ПРОЕКТА
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# === "База данных" в памяти ===
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# === Вспомогательные функции ===
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

async def authenticate_user(db: Session, username: str, password: str) -> Optional[UserInDB]:
    user = users_crud.get_by_username(db, username)  # Добавлены параметры
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta if expires_delta else timedelta(minutes=15)
    )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


# === Зависимости ===
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)  # Добавлена зависимость БД
) -> UserBase:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Не удалось проверить учетные данные",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str | None = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        token_data = TokenData(user_id=user_id)
    except JWTError:
        raise credentials_exception

    user = users_crud.get_user_by_id(db, user_id=token_data.user_id)  # Добавлен вызов функции
    if user is None:
        raise credentials_exception
    return user