from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas import TransactionCreate
from app.services.transaction_service import (
    create_transaction,
    get_transactions,
    delete_transaction
)


router = APIRouter(
    prefix="/transactions",
    tags=["Core"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("")
def create_transaction_endpoint(
    data: TransactionCreate,
    db: Session = Depends(get_db)
):
    return create_transaction(db, data)


@router.get("")
def get_transactions_endpoint(
    category: str | None = None,
    db: Session = Depends(get_db)
):
    return get_transactions(db, category)


@router.delete("/{transaction_id}")
def delete_transaction_endpoint(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    transaction = delete_transaction(db, transaction_id)

    if not transaction:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return {
        "message": "Transaction deleted"
    }