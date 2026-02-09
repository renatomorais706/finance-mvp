from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import database, crud
from .auth import get_current_user
from .gcs_utils import generate_upload_signed_url_v4, generate_download_signed_url_v4
import uuid, os

router = APIRouter()

@router.post("/upload/presign")
def presign_upload(filename: str, db: Session = Depends(database.get_db), current_user=Depends(get_current_user)):
    ext = filename.split('.')[-1] if '.' in filename else ''
    key = f"uploads/{uuid.uuid4()}.{ext}"
    upload_url = generate_upload_signed_url_v4(key)
    comp = crud.create_comprovante(db, key, int(current_user.id))
    return {"uploadUrl": upload_url, "gcs_key": key, "comprovante_id": str(comp.id)}

@router.post("/upload/notify")
def notify_uploaded(comprovante_id: str, gcs_key: str, db: Session = Depends(database.get_db), current_user=Depends(get_current_user)):
    # set arquivo_url to gcs key and enqueue worker
    comp = crud.update_comprovante_status(db, comprovante_id, "processando")
    if comp is None:
        raise HTTPException(status_code=404, detail="Comprovante nÃ£o encontrado")
    # write arquivo_url
    comp.arquivo_url = gcs_key
    db.add(comp); db.commit(); db.refresh(comp)
    # enqueue worker
    try:
        from worker.tasks_vision import process_receipt_googlevision
        process_receipt_googlevision.delay(comprovante_id, gcs_key)
    except Exception as e:
        # log but continue
        print("Erro ao enfileirar:", e)
    return {"ok": True}

@router.get("/receipts/pending")
def list_pending(db: Session = Depends(database.get_db), current_user=Depends(get_current_user)):
    rows = crud.list_comprovantes_by_status(db, "pendente")
    return [ {"id": r.id, "owner_id": r.owner_id, "arquivo_url": r.arquivo_url, "status": r.status, "meta": r.meta} for r in rows ]


