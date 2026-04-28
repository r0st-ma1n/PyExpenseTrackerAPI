from sqlalchemy.orm import Session

from app.models import Transaction


def get_category_budget(
    db: Session,
    category: str,
    limit: float
):
    expenses = db.query(Transaction).filter(
        Transaction.type == "expense",
        Transaction.category == category
    ).all()

    spent = sum(t.amount for t in expenses)

    return {
        "category": category,
        "budget": limit,
        "spent": spent,
        "remaining": limit - spent,
        "over_budget": spent > limit
    }