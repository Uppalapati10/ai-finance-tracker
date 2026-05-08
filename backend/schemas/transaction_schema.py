from pydantic import BaseModel

class TransactionSchema(BaseModel):
    merchant: str
    amount: float
    category: str
    date: str

    class Config:
        from_attributes = True
        