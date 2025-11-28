from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from . import database, models
from .routes_gcs import router as gcs_router
from .auth import router as auth_router

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Finance MVP Full Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # para dev; em produção coloque seu domínio
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(gcs_router, prefix="/api", tags=["upload"])

@app.get("/_health")
def health():
    return {"ok": True}

# Serve arquivos enviados
app.mount('/uploads', StaticFiles(directory='uploads'), name='uploads')


from .routes_transactions import router as transactions_router
app.include_router(transactions_router, prefix="/api/transactions", tags=["transactions"])

