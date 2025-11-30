from typing import Optional

from pydantic import BaseModel, ConfigDict

class Token(BaseModel):
    access_token: str


class TokenData(BaseModel):
    user_id: int