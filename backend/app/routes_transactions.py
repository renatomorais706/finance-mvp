from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from uuid import UUID

from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionRead
from app.core.auth import get_current_user


router = APIRouter(prefix="/transactions", tags=["Transactions"])


# Dependency correta
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@router.post("/", response_model=TransactionRead, status_code=status.HTTP_201_CREATED)
def create_transaction(
    payload: TransactionCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    tx = Transaction(
        **payload.model_dump(),
        user_id=current_user.id
    )

    db.add(tx)
    db.commit()
    db.refresh(tx)

    return tx


# LIST
@router.get("/", response_model=List[TransactionRead])
def list_transactions(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    transactions = (
        db.query(Transaction)
        .filter(Transaction.user_id == current_user.id)
        .order_by(Transaction.created_at.desc())
        .all()
    )
    return transactions


# GET BY ID
@router.get("/{tx_id}", response_model=TransactionRead)
def get_transaction(
    tx_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    tx = db.query(Transaction).filter(Transaction.id == tx_id).first()

    if not tx or tx.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return tx


# UPDATE
@router.put("/{tx_id}", response_model=TransactionRead)
def update_transaction(
    tx_id: UUID,
    payload: TransactionCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    tx = db.query(Transaction).filter(Transaction.id == tx_id).first()

    if not tx or tx.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Transaction not found")

    for key, value in payload.model_dump().items():
        setattr(tx, key, value)

    db.commit()
    db.refresh(tx)

    return tx


# DELETE
@router.delete("/{tx_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(
    tx_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    tx = db.query(Transaction).filter(Transaction.id == tx_id).first()

    if not tx or tx.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Transaction not found")

    db.delete(tx)
    db.commit()

    return None