def categorize_expense(merchant: str) -> str:
    merchant = merchant.lower()

    if "uber" in merchant or "lyft" in merchant:
        return "Transport"
    elif "starbucks" in merchant or "coffee" in merchant:
        return "Food & Beverage"
    elif "amazon" in merchant:
        return "Shopping"
    else:
        return "Other"
    