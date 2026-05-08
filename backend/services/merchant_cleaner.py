import re

KNOWN_MERCHANTS = {
    "walmart": "Walmart",
    "whole": "Whole Foods",
    "costco": "Costco",
    "target": "Target",
    "starbucks": "Starbucks",
    "amazon": "Amazon"
}

def clean_merchant_name(name: str):

    # lowercase
    cleaned = name.lower()

    # remove special chars
    cleaned = re.sub(r"[^a-zA-Z0-9\s]", "", cleaned)

    # normalize spaces
    cleaned = cleaned.strip()

    # known merchant matching
    for key, value in KNOWN_MERCHANTS.items():
        if key in cleaned:
            return value

    return cleaned.title()
