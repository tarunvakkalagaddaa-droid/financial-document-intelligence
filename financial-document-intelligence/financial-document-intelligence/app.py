"""Web interface. Run with: streamlit run app.py"""
import json

import pandas as pd
import streamlit as st

from fdi.pipeline import analyze
from fdi.search import search

st.set_page_config(page_title="Financial Document Intelligence", layout="wide")
st.title("Financial Document Intelligence")

upload = st.file_uploader("Upload a financial document", type=["pdf", "docx", "txt", "csv"])
if upload is None:
    st.info("Upload a file to begin. You can try the files in the samples folder.")
    st.stop()

try:
    result = analyze(upload.name, upload.getvalue())
except Exception as error:  # show any read error to the user
    st.error(f"Could not analyse this file: {error}")
    st.stop()

left, right = st.columns(2)
left.metric("Document type", result["type"])
right.metric("Keyword match share", f"{result['confidence']:.0%}")

for warning in result["warnings"]:
    st.warning(warning)

st.subheader("Extracted figures")
if result["fields"]:
    table = pd.DataFrame(
        [(k.replace("_", " ").title(), v) for k, v in result["fields"].items()],
        columns=["Field", "Amount"],
    )
    st.dataframe(table, hide_index=True, width="stretch")
    st.bar_chart(table.set_index("Field"))
else:
    st.write("No labelled amounts found.")

if result["ratios"]:
    st.subheader("Ratios")
    for column, (name, value) in zip(st.columns(len(result["ratios"])), result["ratios"].items()):
        column.metric(name, value)

if result["dates"]:
    st.subheader("Dates")
    st.write(", ".join(result["dates"]))

st.subheader("Search the document")
question = st.text_input("Type keywords, e.g. total liabilities")
if question:
    hits = search(result["text"], question)
    if not hits:
        st.write("No matching passage.")
    for passage, score in hits:
        st.code(passage, language=None)
        st.caption(f"Relevance {score}")

report = {k: v for k, v in result.items() if k != "text"}
st.download_button("Download report (JSON)", json.dumps(report, indent=2), "report.json")
