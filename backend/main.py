from fastapi import FastAPI

from backend.api.routes.receipts import router as receipt_router
from backend.api.routes.transactions import router as transaction_router
from backend.api.routes.summary import router as summary_router

app = FastAPI(title="AI Finance Tracker")

app.include_router(receipt_router, prefix="/api")
app.include_router(transaction_router, prefix="/api")
app.include_router(summary_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "API is running 🚀"}