from sqlalchemy.orm import Session

from app.models import Transaction
from app.schemas import TransactionCreate


def create_transaction(db: Session, data: TransactionCreate):
    transaction = Transaction(
        title=data.title,
        amount=data.amount,
        type=data.type,
        category=data.category
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return transaction


def get_transactions(db: Session, category: str | None = None):
    query = db.query(Transaction)

    if category:
        query = query.filter(Transaction.category == category)

    return query.order_by(Transaction.id.desc()).all()


def delete_transaction(db: Session, transaction_id: int):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if not transaction:
        return None

    db.delete(transaction)
    db.commit()

    return transaction