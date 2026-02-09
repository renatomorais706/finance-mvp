from pydantic import BaseModel, EmailStr
from typing import Optional, Any, Literal
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID


# ===============================
# USERS / AUTH
# ===============================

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


# ===============================
# COMPROVANTES
# ===============================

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





# ===============================
# TRANSACTIONS (VERSÃO SIMPLIFICADA - MVP ATUAL)
# ✔️ USADA PELO POST /transactions
# ===============================

class TransactionCreateSimple(BaseModel):
    amount: float
    description: Optional[str] = None


class TransactionReadSimple(BaseModel):
    id: UUID
    amount: float
    description: Optional[str]

    class Config:
        orm_mode = True
