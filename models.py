from typing import Optional
from uuid import UUID, uuid4
from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(ge=10, le=99, description="Age must be between 10 and 99")

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: UUID
