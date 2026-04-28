from sqlalchemy.orm import Session

from app.models import Transaction


def get_balance(db: Session):
    transactions = db.query(Transaction).all()

    income = sum(t.amount for t in transactions if t.type == "income")
    expenses = sum(t.amount for t in transactions if t.type == "expense")

    return {
        "income": income,
        "expenses": expenses,
        "balance": income - expenses
    }


def get_monthly_report(db: Session):
    transactions = db.query(Transaction).filter(
        Transaction.type == "expense"
    ).all()

    report = {}

    for t in transactions:
        if t.category not in report:
            report[t.category] = 0

        report[t.category] += t.amount

    return report


def get_dashboard(db: Session):
    transactions = db.query(Transaction).all()

    income = sum(t.amount for t in transactions if t.type == "income")
    expenses = sum(t.amount for t in transactions if t.type == "expense")

    categories = {}

    for t in transactions:
        if t.type == "expense":
            if t.category not in categories:
                categories[t.category] = 0

            categories[t.category] += t.amount

    if categories:
        top_category = max(
            categories.items(),
            key=lambda item: item[1]
        )[0]
    else:
        top_category = None

    return {
        "income": income,
        "expenses": expenses,
        "balance": income - expenses,
        "transactions_count": len(transactions),
        "top_expense_category": top_category,
        "categories": categories
    }