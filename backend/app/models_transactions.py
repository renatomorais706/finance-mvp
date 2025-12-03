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
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True, index=True)
    user_id: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TransactionCreate(TransactionBase):
    pass


