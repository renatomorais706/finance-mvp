from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.utils import get_openapi

from .auth import router as auth_router
from .transactions import router as transactions_router

# =========================
# APP
# =========================
app = FastAPI(title="Finance MVP Backend")

# =========================
# CORS (DEVE VIR ANTES DAS ROTAS)
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Frontend Vite
        "http://localhost:3000",  # Opcional (caso use outro frontend)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# ROUTES
# =========================
app.include_router(
    auth_router,
    prefix="/api/auth",
    tags=["auth"]
)

app.include_router(
    transactions_router,
    prefix="/api/transactions",
    tags=["transactions"]
)

# =========================
# HEALTH
# =========================
@app.get("/_health")
def health():
    return {"ok": True}

# =========================
# STATIC FILES
# =========================
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# =========================
# OPENAPI / SWAGGER (JWT)
# =========================
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Finance MVP Backend",
        version="1.0.0",
        description="API Finance MVP",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }

    openapi_schema["security"] = [
        {"BearerAuth": []}
    ]

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
