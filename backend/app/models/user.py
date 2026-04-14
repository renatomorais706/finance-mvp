from datetime import datetime
from uuid import UUID

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, DateTime

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: UUID = Field(primary_key=True)

    name: str
    email: str = Field(index=True, unique=True)
    hashed_password: str

    is_active: bool = Field(default=True)

    created_at: datetime = Field(
        sa_column=Column(
            DateTime,
            nullable=False,
            default=datetime.utcnow
        )
    )
