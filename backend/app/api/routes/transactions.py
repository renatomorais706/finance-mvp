from fastapi import APIRouter, Depends, status, HTTPException
from sqlmodel import Session
from typing import List
from datetime import datetime
from uuid import UUID

from app.db import get_db
from app.models.transaction import Transaction
from app.schemas import TransactionCreate, TransactionRead
from app.api.routes.auth import get_current_user
from app.models.user import User

router = APIRouter(tags=["transactions"])


@router.get("/", response_model=List[TransactionRead])
def list_transactions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(Transaction)
        .filter(Transaction.user_id == current_user.id)
        .order_by(Transaction.created_at.desc())
        .all()
    )


@router.post(
    "/",
    response_model=TransactionRead,
    status_code=status.HTTP_201_CREATED,
)
def create_transaction(
    data: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    transaction = Transaction(
        amount=data.amount,
        description=data.description,
        type=data.type,
        category=data.category,
        date=data.date,
        user_id=current_user.id,
        created_at=datetime.utcnow(),
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return transaction


# 🔴 NOVO — DELETE
@router.delete("/{transaction_id}", status_code=204)
def delete_transaction(
    transaction_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transação não encontrada")

    if transaction.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Não autorizado")

    db.delete(transaction)
    db.commit()

    return
# 🔵 UPDATE
@router.put("/{transaction_id}", response_model=TransactionRead)
def update_transaction(
    transaction_id: UUID,
    data: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transação não encontrada")

    if transaction.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Não autorizado")

    transaction.amount = data.amount
    transaction.type = data.type
    transaction.category = data.category
    transaction.date = data.date
    transaction.description = data.description

    db.commit()
    db.refresh(transaction)

    return transaction