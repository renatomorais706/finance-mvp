from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.auth import router as auth_router
from app.api.routes.transactions import router as transactions_router

# 👇 IMPORT CORRETO PARA SQLMODEL
from sqlmodel import SQLModel
from app.database.session import engine

# 👇 IMPORTA MODELS (IMPORTANTE)
import app.models

app = FastAPI(
    title="Finance MVP Backend",
    version="0.1.0"
)

# 👇 CRIA TABELAS CORRETAMENTE
SQLModel.metadata.create_all(engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(transactions_router, prefix="/api/transactions", tags=["transactions"])


@app.get("/_health")
def health():
    return {"status": "ok"}