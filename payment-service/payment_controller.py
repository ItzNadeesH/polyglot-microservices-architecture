from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict

router = APIRouter()

payments: List[Dict] = []
id_counter = 1

class Payment(BaseModel):
    amount: float
    method: str

@router.get("/")
def get_payments():
    return payments

@router.post("/process", status_code=201)
def process_payment(payment: Payment):
    global id_counter
    payment_data = payment.dict()
    payment_data["id"] = id_counter
    payment_data["status"] = "SUCCESS"
    id_counter += 1
    payments.append(payment_data)
    return payment_data

@router.get("/{payment_id}")
def get_payment(payment_id: int):
    for p in payments:
        if p["id"] == payment_id:
            return p
    raise HTTPException(status_code=404, detail="Payment not found")