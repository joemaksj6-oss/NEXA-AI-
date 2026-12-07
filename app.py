from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="NEXA", layout="wide", initial_sidebar_state="collapsed")
st.markdown(
    """
    <style>
    header, footer, [data-testid="stToolbar"] {display:none !important}
    .block-container {padding:0 !important; max-width:100% !important}
    iframe {height:100vh !important; width:100% !important; border:0}
    </style>
    """,
    unsafe_allow_html=True,
)

page = (Path(__file__).parent / "nexa.html").read_text(encoding="utf-8")
components.html(page, height=900, scrolling=True)
