from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="DSO Market Navigator", layout="wide")

# Trim Streamlit's default padding so the embedded page fills the view.
st.markdown(
    "<style>.block-container{padding:0 !important;max-width:100% !important}"
    "header,footer{visibility:hidden}</style>",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=3200, scrolling=True)
