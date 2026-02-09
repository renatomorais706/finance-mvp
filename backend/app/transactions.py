from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, status, Body, HTTPException
from sqlalchemy.orm import Session
from sqlmodel import select

from .database import get_db
from .models_transactions import Transaction
from .auth import get_current_user
from .models import User

router = APIRouter()

# =========================
# LISTAR TRANSAÇÕES
# =========================
@router.get("/", response_model=List[dict])
def list_transactions(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    result = db.execute(
        select(Transaction)
        .where(Transaction.user_id == current_user.id)
        .order_by(Transaction.id.desc())
    ).scalars().all()

    return [
        {
            "id": str(tx.id),
            "amount": tx.amount,
            "description": tx.description,
        }
        for tx in result
    ]


# =========================
# CRIAR TRANSAÇÃO
# =========================
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_transaction(
    payload: dict = Body(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # validação manual mínima
    if "amount" not in payload:
        raise HTTPException(status_code=400, detail="amount is required")

    tx = Transaction(
        amount=payload["amount"],
        description=payload.get("description"),
        user_id=current_user.id,
    )

    db.add(tx)
    db.commit()
    db.refresh(tx)

    return {
        "id": str(tx.id),
        "amount": tx.amount,
        "description": tx.description,
    }
