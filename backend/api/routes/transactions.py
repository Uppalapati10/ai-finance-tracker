from fastapi import APIRouter
from backend.db.session import SessionLocal
from backend.models.transaction import Transaction

router = APIRouter()

@router.get("/transactions")
def get_transactions():

    db = SessionLocal()

    transactions = db.query(Transaction).all()

    return transactions
