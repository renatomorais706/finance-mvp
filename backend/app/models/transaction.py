from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional

from sqlmodel import Field, Relationship

from .base import BaseModel


class Transaction(BaseModel, table=True):
    __tablename__ = "transactions"

    id: UUID = Field(default_factory=uuid4, primary_key=True)

    amount: float
    description: Optional[str] = None

    user_id: UUID = Field(foreign_key="users.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    user: "User" = Relationship(back_populates="transactions")
