from typing import Optional
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema

class UserBase(BaseSchema):
    email: str
    is_active: bool = True

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseSchema):
    email: Optional[str] = None
    is_active: Optional[bool] = None
    password: Optional[str] = None

class UserRead(UserBase, UUIDSchema, TimestampSchema):
    pass
