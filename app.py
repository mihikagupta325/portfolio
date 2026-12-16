"""Mihika Gupta's engineering portfolio, served with Streamlit.

Run it locally:
    pip install -r requirements.txt
    streamlit run app.py
"""
import streamlit as st
import streamlit.components.v1 as components

from portfolio.render import build_site

st.set_page_config(page_title="Mihika Gupta", page_icon="📐", layout="wide",
                   initial_sidebar_state="collapsed")

# Hide Streamlit's own header/menu and let the portfolio fill the whole window.
st.markdown(
    """
    <style>
      header, footer, #MainMenu, [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"] {display: none !important;}
      html, body, .stApp {background: #1c1c1e; overflow: hidden;}
      .block-container, [data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
      [data-testid="stVerticalBlock"] {gap: 0 !important;}
      iframe {display: block; width: 100%; height: 100vh !important; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def page():
    return build_site(static_prefix="app/static/")


components.html(page(), height=900, scrolling=True)
