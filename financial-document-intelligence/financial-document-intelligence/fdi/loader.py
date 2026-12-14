"""Read text out of PDF, DOCX, TXT and CSV files."""
import csv
import io
from pathlib import Path

SUPPORTED = (".pdf", ".docx", ".txt", ".csv")


def load_text(name: str, data: bytes) -> str:
    """Return the plain text of a file, given its name and raw bytes."""
    ext = Path(name).suffix.lower()
    if ext == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if ext == ".docx":
        from docx import Document
        doc = Document(io.BytesIO(data))
        lines = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            lines += ["  ".join(c.text for c in row.cells) for row in table.rows]
        return "\n".join(lines)
    if ext == ".csv":
        rows = csv.reader(io.StringIO(data.decode("utf-8-sig", errors="replace")))
        return "\n".join("  ".join(row) for row in rows)
    if ext == ".txt":
        return data.decode("utf-8-sig", errors="replace")
    raise ValueError(f"Unsupported file type '{ext}'. Use one of: {', '.join(SUPPORTED)}")
