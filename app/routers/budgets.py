from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.services.budget_service import get_category_budget


router = APIRouter(
    prefix="/budget",
    tags=["Budgets"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{category}")
def category_budget_endpoint(
    category: str,
    limit: float,
    db: Session = Depends(get_db)
):
    return get_category_budget(db, category, limit)