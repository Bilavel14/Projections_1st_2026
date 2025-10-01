import streamlit as st
from pathlib import Path
from streamlit.components.v1 import html

st.set_page_config(page_title="Monsoon 2026 Outlook (Pakistan)", layout="wide")

st.title("Monsoon 2026 Outlook for Pakistan: Key Climatic Triggers and Adaptation Strategy")
st.caption("Single HTML dashboard embedded below (index.html).")

path = Path("index.html")   # your merged file name
if not path.exists():
    st.error("index.html not found in repo root. Please upload it.")
else:
    content = path.read_text(encoding="utf-8", errors="ignore")
    html(content, height=950, scrolling=True)

st.markdown("---")
st.write("Tip: To update, replace **index.html** and refresh.")
