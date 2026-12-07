from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="NEXA", layout="wide")

page = (Path(__file__).parent / "nexa.html").read_text(encoding="utf-8")
components.html(page, height=1300, scrolling=True)
