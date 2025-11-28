from pydantic import BaseModel, EmailStr
from typing import Optional, Any

class UserCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str

class UserOut(BaseModel):
    id: int
    nome: str
    email: EmailStr
    role: str
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class ComprovanteCreate(BaseModel):
    arquivo_url: Optional[str]
    owner_id: Optional[int]

class ComprovanteOut(BaseModel):
    id: int
    owner_id: Optional[int]
    arquivo_url: Optional[str]
    status: str
    meta: Optional[Any]
    class Config:
        orm_mode = True
