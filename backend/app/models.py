from sqlalchemy import Column, String, Boolean, DateTime, Text, JSON, text
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True, server_default=text("gen_random_uuid()"))
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=True)
    hashed_password = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Comprovante(Base):
    __tablename__ = "comprovantes"

    id = Column(String, primary_key=True, index=True, server_default=text("gen_random_uuid()"))
    owner_id = Column(String, nullable=True, index=True)
    arquivo_url = Column(String, nullable=True)
    status = Column(String, default="pendente", index=True)
    meta = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


