from datetime import datetime
from uuid import UUID, uuid4

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, DateTime


class Transaction(SQLModel, table=True):
    __tablename__ = "transactions"

    id: UUID = Field(default_factory=uuid4, primary_key=True)

    amount: float
    description: str | None = None

    type: str
    category: str
    date: datetime

    user_id: UUID

    created_at: datetime = Field(
        sa_column=Column(DateTime, default=datetime.utcnow)
    )