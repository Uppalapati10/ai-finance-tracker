from fastapi import APIRouter
from sqlalchemy import func

from backend.db.session import SessionLocal
from backend.models.transaction import Transaction

router = APIRouter()

@router.get("/summary")
def get_summary():

    db = SessionLocal()

    transactions = db.query(Transaction).all()

    total_spent = db.query(
        func.sum(Transaction.amount)
    ).scalar()

    transaction_count = db.query(
        Transaction
    ).count()

    category_breakdown = db.query(
        Transaction.category,
        func.sum(Transaction.amount)
    ).group_by(
        Transaction.category
    ).all()

    merchant_breakdown = db.query(
        Transaction.merchant,
        func.sum(Transaction.amount)
    ).group_by(
        Transaction.merchant
    ).all()

    return {
        "total_spent": total_spent or 0,
        "transaction_count": transaction_count,
        "category_breakdown": [
            {
                "category": c[0],
                "amount": c[1]
            }
            for c in category_breakdown
        ],
        "merchant_breakdown": [
            {
                "merchant": m[0],
                "amount": m[1]
            }
            for m in merchant_breakdown
        ]
    }
