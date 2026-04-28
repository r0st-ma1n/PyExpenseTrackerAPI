from enum import Enum

from pydantic import BaseModel


class TransactionType(str, Enum):
    income = "income"
    expense = "expense"


class TransactionCreate(BaseModel):
    title: str
    amount: float
    type: TransactionType
    category: str