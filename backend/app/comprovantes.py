from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status
from sqlalchemy.orm import Session
import os
from uuid import uuid4
from typing import List

from .database import get_db
from .models import Comprovante, User
from .auth import get_current_user

router = APIRouter(prefix="/api/comprovantes")

UPLOAD_DIR = "/app/uploads"

# garante que exista a pasta de uploads
os.makedirs(UPLOAD_DIR, exist_ok=True)

class ComprovanteOut:
    def __init__(self, id, owner_id, arquivo_url, status, meta, created_at):
        self.id = id
        self.owner_id = owner_id
        self.arquivo_url = arquivo_url
        self.status = status
        self.meta = meta
        self.created_at = created_at

@router.get("/", response_model=List[dict])
def list_comprovantes(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    rows = db.query(Comprovante).filter(Comprovante.owner_id == str(current_user.id)).order_by(Comprovante.created_at.desc()).all()
    out = []
    for r in rows:
        out.append({
            "id": r.id,
            "owner_id": r.owner_id,
            "arquivo_url": r.arquivo_url,
            "status": r.status,
            "meta": r.meta,
            "created_at": r.created_at.isoformat() if r.created_at else None
        })
    return out

@router.post("/", response_model=dict, status_code=201)
def upload_comprovante(file: UploadFile = File(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # validação simples
    if not file.filename:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Arquivo inválido")

    # cria nome único
    ext = os.path.splitext(file.filename)[1]
    fname = f"{uuid4().hex}{ext}"
    dest_path = os.path.join(UPLOAD_DIR, fname)

    # grava arquivo
    try:
        with open(dest_path, "wb") as f:
            content = file.file.read()
            f.write(content)
    finally:
        file.file.close()

    arquivo_url = f"/uploads/{fname}"

    # insere registro no DB
    comp = Comprovante(owner_id=str(current_user.id), arquivo_url=arquivo_url, status="pendente", meta=None)
    db.add(comp)
    db.commit()
    db.refresh(comp)

    return {
        "id": comp.id,
        "arquivo_url": arquivo_url,
        "status": comp.status,
        "created_at": comp.created_at.isoformat() if comp.created_at else None
    }


