from pydantic import BaseModel
from datetime import datetime


class UserCreate(BaseModel):
    email: str
    name:str
    password:str

class UserOut(BaseModel):
    id: int
    email: str
    name: str

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'

class LoginRequest(BaseModel):
    email: str
    password: str

class PostCreate(BaseModel):
    title:str
    content:str

class PostOut(BaseModel):
    id:int
    title: str
    content: str
    created_at: datetime
    updated_at: datetime | None
    author_id: int

    class Config:
        orm_mode = True




    