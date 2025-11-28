from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import select
from .db import get_session
from .models_transaction import Transaction, TransactionCreate
from sqlmodel import Session

router = APIRouter(prefix=\"/api/transactions\", tags=[\"transactions\"])

# tenta importar dependência de autenticação do seu projeto
try:
    from app.auth import get_current_user as _get_current_user  # ajuste se necessário
    def get_current_user():
        return _get_current_user()
except Exception:
    # fallback para desenvolvimento (user_id = 1)
    def fake_current_user():
        class User:
            id = 1
        return User()
    def get_current_user():
        return fake_current_user()

@router.get(\"/\", response_model=List[Transaction])
def list_transactions(session: Session = Depends(get_session), current_user = Depends(get_current_user)):
    stmt = select(Transaction).where(Transaction.user_id == current_user.id).order_by(Transaction.date.desc())
    results = session.exec(stmt).all()
    return results

@router.post(\"/\", response_model=Transaction, status_code=201)
def create_transaction(payload: TransactionCreate, session: Session = Depends(get_session), current_user = Depends(get_current_user)):
    t = Transaction.from_orm(payload)
    t.user_id = current_user.id
    session.add(t)
    session.commit()
    session.refresh(t)
    return t
