# Financial Document Intelligence

A basic project that reads financial documents and extracts useful information.
It runs fully offline and needs no API key.

## Features
- Upload PDF, DOCX, TXT or CSV files
- Detect the type: invoice, balance sheet, income statement, bank statement
- Extract key amounts and dates
- Calculate ratios (margins, current ratio, debt to equity, return on assets)
- Flag problems (totals that do not add up, net loss, low liquidity)
- Keyword search inside the document (TF-IDF)
- Download the result as JSON

## Setup (Python 3.10 or newer)

    python -m venv .venv
    .venv\Scripts\activate          (Windows)
    source .venv/bin/activate       (macOS / Linux)
    pip install -r requirements.txt

## Run

    streamlit run app.py                     web app
    python cli.py samples/invoice.txt        command line
    python -m pytest                         tests

## How it works

    file -> loader -> classifier -> extractor -> analyzer -> app / CLI
                                        search (TF-IDF) -----^

| File | Purpose |
|---|---|
| fdi/loader.py | Reads text from files |
| fdi/classifier.py | Keyword-based document type |
| fdi/extractor.py | Regex extraction of amounts and dates |
| fdi/analyzer.py | Ratios and checks |
| fdi/search.py | Passage search |
| fdi/pipeline.py | Joins the steps |

## Limitations
- Rule based: a label must be at the start of its line, followed by its amount.
- With several year columns, only the first amount is taken.
- Units such as "in lakhs" or "in millions" are not converted.
- Scanned documents need OCR, which is not included.
- The sample data is fictional.

## Ideas for extension
OCR (Tesseract), an ML classifier, table extraction, or an LLM for question answering.
