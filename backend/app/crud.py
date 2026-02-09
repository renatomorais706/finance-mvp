from sqlalchemy.orm import Session
from . import models
from datetime import datetime

def create_user(db: Session, nome: str, email: str, hashed_password: str):
    u = models.User(nome=nome, email=email, hashed_password=hashed_password)
    db.add(u); db.commit(); db.refresh(u)
    return u

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_id(db: Session, id: int):
    return db.query(models.User).get(id)

def create_comprovante(db: Session, gcs_key: str, owner_id: str | int | None):
    c = models.Comprovante(arquivo_url=gcs_key, owner_id=owner_id, status="pendente")
    db.add(c); db.commit(); db.refresh(c)
    return c

def update_comprovante_status(db: Session, comprovante_id: str, status: str, meta: dict | None = None):
    c = db.query(models.Comprovante).get(int(comprovante_id))
    if not c:
        return None
    c.status = status
    if meta is not None:
        c.meta = meta
    c.updated_at = datetime.utcnow()
    db.add(c); db.commit(); db.refresh(c)
    return c

def list_comprovantes_by_status(db: Session, status: str):
    return db.query(models.Comprovante).filter(models.Comprovante.status == status).all()


