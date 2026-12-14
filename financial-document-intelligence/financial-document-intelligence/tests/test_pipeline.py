from pathlib import Path

import pytest

from fdi.analyzer import checks
from fdi.extractor import extract_fields
from fdi.pipeline import analyze
from fdi.search import search

SAMPLES = Path(__file__).parent.parent / "samples"


def run(name):
    return analyze(name, (SAMPLES / name).read_bytes())


def test_balance_sheet():
    r = run("balance_sheet.txt")
    assert r["type"] == "Balance Sheet"
    assert r["fields"]["total_assets"] == 2_000_000
    assert r["ratios"]["Current ratio"] == 2.12
    assert r["warnings"] == []


def test_income_statement():
    r = run("income_statement.txt")
    assert r["type"] == "Income Statement"
    assert r["ratios"]["Net margin %"] == 12.0


def test_invoice():
    r = run("invoice.txt")
    assert r["type"] == "Invoice"
    assert r["fields"]["tax"] == 9000
    assert r["fields"]["total_due"] == 59000
    assert r["warnings"] == []


def test_negative_and_mismatch():
    assert extract_fields("Net Income: (500)")["net_income"] == -500
    assert checks({"subtotal": 10, "tax": 2, "total_due": 20})


def test_search():
    hits = search(run("invoice.txt")["text"], "amount due")
    assert "59,000" in hits[0][0]


def test_unsupported_and_empty():
    with pytest.raises(ValueError):
        analyze("a.xyz", b"data")
    with pytest.raises(ValueError):
        analyze("a.txt", b"   ")
