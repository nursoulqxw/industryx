from datetime import datetime

from pydantic import EmailStr

from app.models.user import AccountType
from sqlmodel import SQLModel


class UserCreate(SQLModel):
    email: EmailStr
    password: str
    account_type: AccountType = AccountType.buyer


class UserRead(SQLModel):
    id: int
    email: str
    account_type: AccountType
    is_active: bool
    created_at: datetime


class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
