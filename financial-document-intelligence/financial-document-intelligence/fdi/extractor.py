"""Pull labelled amounts and dates out of document text."""
import re

# field name -> labels it may appear under (lower case)
FIELDS = {
    "revenue": ["total revenue", "revenue", "net sales"],
    "gross_profit": ["gross profit"],
    "operating_expenses": ["total operating expenses", "operating expenses"],
    "net_income": ["net income", "net profit"],
    "current_assets": ["total current assets", "current assets"],
    "total_assets": ["total assets"],
    "current_liabilities": ["total current liabilities", "current liabilities"],
    "total_liabilities": ["total liabilities"],
    "equity": ["total equity", "shareholders' equity", "shareholders equity"],
    "subtotal": ["subtotal", "sub total"],
    "tax": ["gst", "tax", "vat"],
    "total_due": ["total amount due", "amount due", "grand total"],
    "opening_balance": ["opening balance"],
    "closing_balance": ["closing balance"],
}

# 1,234.50  |  12,34,567  |  (500)  |  -500, optionally after a currency mark
AMOUNT = r"(?:₹|\$|€|£|rs\.?|inr|usd)?\s*(\(?-?\d[\d,]*(?:\.\d+)?\)?)"
DATE = re.compile(
    r"\b(\d{4}-\d{2}-\d{2}|\d{1,2}[/-]\d{1,2}[/-]\d{4}|"
    r"\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{4})\b"
)


def to_number(raw: str) -> float:
    negative = raw.startswith("(") and raw.endswith(")")
    value = float(raw.strip("()").replace(",", ""))
    return -value if negative else value


def extract_fields(text: str) -> dict:
    """Return {field: amount}. A label must start its line."""
    found = {}
    lines = [line.strip().lower() for line in text.splitlines()]
    for field, labels in FIELDS.items():
        for label in labels:
            # allows "Tax (18%): 900" and "Revenue ....... 1,000"
            pattern = re.compile(
                rf"^{re.escape(label)}\b\s*(?:\([^)\d]*\d*(?:\.\d+)?%[^)]*\))?"
                rf"[\s:.|=-]*?{AMOUNT}(?![%\d])"
            )
            match = next((m for m in map(pattern.match, lines) if m), None)
            if match:
                found[field] = to_number(match.group(1))
                break
    return found


def extract_dates(text: str) -> list:
    return list(dict.fromkeys(DATE.findall(text)))
