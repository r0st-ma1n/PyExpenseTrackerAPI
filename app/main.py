from fastapi import FastAPI

import app.models

from app.database import Base, engine
from app.routers.transactions import router as transactions_router
from app.routers.analytics import router as analytics_router
from app.routers.budgets import router as budgets_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Expense Tracker API",
    description="API for tracking income, expenses, budgets and reports.",
    version="1.0.0"
)


@app.get("/", tags=["System"])
def health():
    return {
        "status": "expense tracker running"
    }


app.include_router(transactions_router)
app.include_router(analytics_router)
app.include_router(budgets_router)