import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Numeric, String
from sqlalchemy.dialects.postgresql import UUID

from app.database.base import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        nullable=False
    )

    amount = Column(
        Numeric(10, 2),  # precisão para valores monetários
        nullable=False
    )

    type = Column(
        String,
        nullable=False
    )  # "income" ou "expense"

    category = Column(
        String,
        nullable=False
    )

    date = Column(
        DateTime,
        nullable=False
    )

    description = Column(
        String,
        nullable=True
    )

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )