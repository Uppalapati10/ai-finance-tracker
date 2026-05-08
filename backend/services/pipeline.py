import shutil
from backend.services.ocr_service import extract_text
from backend.services.llm_service import extract_receipt_data
from backend.services.categorization import categorize_expense
from backend.db.session import SessionLocal
from backend.models.transaction import Transaction

async def process_receipt(file):
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # OCR
    raw_text = extract_text(file_path)

    # LLM extraction
    structured = extract_receipt_data(raw_text)

    # Categorization
    category = categorize_expense(structured.get("merchant", ""))

    # Save to DB
    db = SessionLocal()
    transaction = Transaction(
        merchant=structured.get("merchant"),
        amount=float(structured.get("total_amount", 0)),
        date=structured.get("date"),
        category=category,
        raw_text=raw_text
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    db.close()
    existing = db.query(Transaction).filter(Transaction.raw_text == raw_text).first()

    if existing:
        return { "message": "Duplicate receipt detected"}
    return {
        "raw_text": raw_text,
        "structured": structured,
        "category": category
    }
