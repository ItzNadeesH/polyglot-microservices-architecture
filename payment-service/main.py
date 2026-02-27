from fastapi import FastAPI
from payment_controller import router as payment_router

app = FastAPI()

app.include_router(payment_router, prefix="/payments", tags=["Payments"])