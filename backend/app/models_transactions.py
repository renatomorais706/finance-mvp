# backend/app/models_transactions.py
from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import date, datetime
from uuid import uuid4

class TransactionBase(SQLModel):
    title: str
    type: str  # 'income' or 'expense'
    amount: float
    category: Optional[str] = None
    date: date

class Transaction(TransactionBase, table=True):
    # Usamos UUID string para ficar compatível com os IDs de usuário do projeto
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True, index=True)
    user_id: str = Field(index=True)  # vinculado ao id do user (uuid string)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TransactionCreate(TransactionBase):
    pass
