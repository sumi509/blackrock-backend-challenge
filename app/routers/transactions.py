from fastapi import APIRouter
from typing import List
from pydantic import BaseModel
from app.services.transaction_service import build_transactions
from app.services.performance_service import track_api

router = APIRouter()


class Transaction(BaseModel):
    date: str
    amount: float


@router.post("/transactions:parse")
@track_api("/transactions:parse")
def parse_transactions(data: List[Transaction]):
    transactions_input = [t.model_dump() for t in data]

    transactions, total_amount, total_ceiling = build_transactions(transactions_input)

    return {
        "transactions": transactions,
        "total_amount": total_amount,
        "total_ceiling": total_ceiling
    }