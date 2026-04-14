from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional, Literal


class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0)
    type: Literal["income", "expense"]
    category: str
    date: datetime
    description: Optional[str] = None


class TransactionCreate(TransactionBase):
    pass


class TransactionRead(TransactionBase):
    id: UUID
    user_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True