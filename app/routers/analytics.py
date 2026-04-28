from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.services.analytics_service import (
    get_balance,
    get_monthly_report,
    get_dashboard
)


router = APIRouter(
    tags=["Analytics"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/balance")
def get_balance_endpoint(db: Session = Depends(get_db)):
    return get_balance(db)


@router.get("/reports/monthly")
def monthly_report_endpoint(db: Session = Depends(get_db)):
    return get_monthly_report(db)


@router.get("/dashboard")
def dashboard_endpoint(db: Session = Depends(get_db)):
    return get_dashboard(db)