# backend/app/routes_transactions.py
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session, select
from .models_transactions import Transaction, TransactionCreate
from .auth import get_current_user
from .db import engine   # seu projeto tem um módulo db com "engine"

router = APIRouter()

# helper: cria sessão
def get_session():
    with Session(engine) as session:
        yield session

# Create
@router.post("/", response_model=Transaction, status_code=status.HTTP_201_CREATED)
def create_transaction(payload: TransactionCreate, current_user=Depends(get_current_user)):
    # converte payload para Transaction e força user_id
    tx = Transaction(**payload.dict())
    tx.user_id = current_user.id
    with Session(engine) as session:
        session.add(tx)
        session.commit()
        session.refresh(tx)
        return tx

# List (só do usuário atual)
@router.get("/", response_model=List[Transaction])
def list_transactions(current_user=Depends(get_current_user)):
    with Session(engine) as session:
        statement = select(Transaction).where(Transaction.user_id == current_user.id).order_by(Transaction.created_at.desc())
        results = session.exec(statement).all()
        return results

# Get by id (só se pertencer ao usuário)
@router.get("/{tx_id}", response_model=Transaction)
def get_transaction(tx_id: str, current_user=Depends(get_current_user)):
    with Session(engine) as session:
        tx = session.get(Transaction, tx_id)
        if not tx or tx.user_id != current_user.id:
            raise HTTPException(status_code=404, detail="Transaction not found")
        return tx

# Update (substitui fields — retorna 200)
@router.put("/{tx_id}", response_model=Transaction)
def update_transaction(tx_id: str, payload: TransactionCreate, current_user=Depends(get_current_user)):
    with Session(engine) as session:
        tx = session.get(Transaction, tx_id)
        if not tx or tx.user_id != current_user.id:
            raise HTTPException(status_code=404, detail="Transaction not found")
        for k, v in payload.dict().items():
            setattr(tx, k, v)
        session.add(tx)
        session.commit()
        session.refresh(tx)
        return tx

# Delete
@router.delete("/{tx_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(tx_id: str, current_user=Depends(get_current_user)):
    with Session(engine) as session:
        tx = session.get(Transaction, tx_id)
        if not tx or tx.user_id != current_user.id:
            raise HTTPException(status_code=404, detail="Transaction not found")
        session.delete(tx)
        session.commit()
        return None
