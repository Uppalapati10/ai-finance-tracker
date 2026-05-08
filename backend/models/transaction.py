from sqlalchemy import Column, Integer, String, Float, Date
from backend.db.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    merchant = Column(String)
    amount = Column(Float)
    category = Column(String)
    date = Column(String)
    raw_text = Column(String)