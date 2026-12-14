"""Financial ratios and consistency checks."""


def _ratio(fields, top, bottom):
    if top in fields and fields.get(bottom):
        return fields[top] / fields[bottom]
    return None


def ratios(fields: dict) -> dict:
    specs = {
        "Gross margin %": ("gross_profit", "revenue", 100),
        "Net margin %": ("net_income", "revenue", 100),
        "Current ratio": ("current_assets", "current_liabilities", 1),
        "Debt to equity": ("total_liabilities", "equity", 1),
        "Return on assets %": ("net_income", "total_assets", 100),
    }
    result = {}
    for name, (top, bottom, scale) in specs.items():
        value = _ratio(fields, top, bottom)
        if value is not None:
            result[name] = round(value * scale, 2)
    return result


def checks(fields: dict) -> list:
    """Return human-readable warnings."""
    warnings = []

    def mismatch(total, a, b, message):
        if {total, a, b} <= fields.keys() and abs(fields[a] + fields[b] - fields[total]) > 1:
            warnings.append(message)

    mismatch("total_assets", "total_liabilities", "equity",
             "Assets do not equal liabilities plus equity.")
    mismatch("total_due", "subtotal", "tax",
             "Invoice total does not equal subtotal plus tax.")
    if fields.get("net_income", 0) < 0:
        warnings.append("The document reports a net loss.")
    current = _ratio(fields, "current_assets", "current_liabilities")
    if current is not None and current < 1:
        warnings.append("Current ratio is below 1: possible short-term liquidity risk.")
    return warnings
