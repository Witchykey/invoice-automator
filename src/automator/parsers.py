from __future__ import annotations
import re
from typing import Optional, Dict

AMOUNT_RE = re.compile(r"(?:(?:USD|EUR|\$)\s*)?(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)\b")
DATE_RE = re.compile(r"\b(\d{4}[-/]\d{1,2}[-/]\d{1,2}|\d{1,2}[-/]\d{1,2}[-/]\d{2,4})\b", re.IGNORECASE)
VENDOR_RE = re.compile(r"(?i)(?:vendor|from|billed\s*by)[:\s]*([A-Za-z0-9 .,&\-]{2,60})")

def parse_amount(text: str) -> Optional[float]:
    m = AMOUNT_RE.search(text.replace("\n", " "))
    if not m:
        return None
    s = m.group(1).replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None

def parse_date(text: str) -> Optional[str]:
    m = DATE_RE.search(text)
    return m.group(1) if m else None

def parse_vendor(text: str) -> Optional[str]:
    m = VENDOR_RE.search(text)
    return m.group(1).strip() if m else None

def parse_invoice(text: str) -> Dict[str, str | float | None]:
    return {
        "vendor": parse_vendor(text),
        "date": parse_date(text),
        "amount": parse_amount(text),
    }
