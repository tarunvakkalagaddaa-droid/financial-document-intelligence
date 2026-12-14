"""Run the whole analysis on one document."""
from .analyzer import checks, ratios
from .classifier import classify
from .extractor import extract_dates, extract_fields
from .loader import load_text


def analyze(name: str, data: bytes) -> dict:
    text = load_text(name, data)
    if not text.strip():
        raise ValueError("No text found. Scanned or image-only files need OCR first.")
    doc_type, confidence = classify(text)
    fields = extract_fields(text)
    return {
        "file": name,
        "type": doc_type,
        "confidence": confidence,
        "dates": extract_dates(text),
        "fields": fields,
        "ratios": ratios(fields),
        "warnings": checks(fields),
        "text": text,
    }
