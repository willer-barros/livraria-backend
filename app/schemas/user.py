from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum

class UserRole(str, Enum):
    GESTOR = "gestor"
    VENDEDOR = "vendedor"
    CLIENTE = "cliente"


class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str
    role: Optional[UserRole] = UserRole.CLIENTE


class UserResponse(UserBase):
    id: int
    role: UserRole

    class Config:
        from_attrinutes = True


class Token(BaseModel):
    access_token: str
    token_type: str