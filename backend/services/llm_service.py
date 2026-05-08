import re
from backend.services.merchant_cleaner import clean_merchant_name

def extract_receipt_data(text: str):

    lines = text.splitlines()

    # Clean lines
    lines = [line.strip() for line in lines if line.strip()]

    merchant = "Unknown"

    # Common junk/slogan words
    ignore_words = [
        "save money",
        "live better",
        "subtotal",
        "tax",
        "total",
        "items sold"
    ]

    # Find first meaningful merchant line
    for line in lines[:10]:

        lower_line = line.lower()

        if any(word in lower_line for word in ignore_words):
            continue

        # likely merchant candidate
        if len(line) > 2:
            merchant = clean_merchant_name(line)
            break

    # Extract total
    total_match = re.search(r"TOTAL\s+(\d+\.\d+)", text)

    if not total_match:
        total_match = re.search(r"SUBTOTAL\s+(\d+\.\d+)", text)

    total_amount = (
        total_match.group(1)
        if total_match
        else "0.00"
    )

    # Extract date
    date_match = re.search(r"(\d{2}/\d{2}/\d{2})", text)

    date = (
        date_match.group(1)
        if date_match
        else "Unknown"
    )

    return {
        "merchant": merchant,
        "date": date,
        "total_amount": total_amount
    }
