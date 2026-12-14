"""Guess the document type from keywords."""

KEYWORDS = {
    "Invoice": ["invoice", "bill to", "amount due", "subtotal", "due date"],
    "Balance Sheet": ["balance sheet", "total assets", "total liabilities",
                      "current assets", "equity"],
    "Income Statement": ["income statement", "profit and loss", "revenue",
                         "operating expenses", "net profit", "net income"],
    "Bank Statement": ["bank statement", "account number", "opening balance",
                       "closing balance", "withdrawal", "deposit"],
}


def classify(text: str):
    """Return (document_type, confidence between 0 and 1)."""
    low = text.lower()
    scores = {name: sum(k in low for k in words) for name, words in KEYWORDS.items()}
    best = max(scores, key=scores.get)
    total = sum(scores.values())
    if scores[best] == 0:
        return "Unknown", 0.0
    return best, round(scores[best] / total, 2)
