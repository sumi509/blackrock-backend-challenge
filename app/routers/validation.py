from fastapi import APIRouter
from typing import List
from pydantic import BaseModel
from app.services.validation_service import validate_transactions
from app.services.performance_service import track_api

router = APIRouter()


class Transaction(BaseModel):
    date: str
    amount: float


class ValidationRequest(BaseModel):
    wage: float
    transactions: List[Transaction]


@router.post("/transactions:validator")
@track_api("/transactions:validator")
def validate(request: ValidationRequest):
    transactions_input = [t.model_dump() for t in request.transactions]

    valid, invalid = validate_transactions(transactions_input)

    return {
        "valid_transactions": valid,
        "invalid_transactions": invalid
    }