from .config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Usa o DATABASE_URL vindo do .env via settings
SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL

# criar engine
engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)

# criar sessÃ£o
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# base para os modelos
Base = declarative_base()

# dependÃªncia para FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


