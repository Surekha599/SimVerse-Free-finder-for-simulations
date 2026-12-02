"""SIMVERSE on Streamlit.

Streamlit runs Python, not HTML, so it needs an entry point. This thin wrapper
embeds the static site in index.html, unchanged, in a frame that fills the
browser window. Navigation, search and all data stay in index.html; nothing
here changes the site.

Deploy: set the app's "Main file path" to streamlit_app.py
"""

from pathlib import Path

import streamlit as st

INDEX_HTML = Path(__file__).with_name("index.html")

# Hide Streamlit's own header, toolbar, sidebar and padding, and make the frame
# as tall as the window, so the site looks exactly as it does on its own.
# The empty marker div lets the second rule hide this very element.
CHROME_CSS = """
<style>
  header[data-testid="stHeader"], header[data-testid="stAppHeader"],
  [data-testid="stToolbar"], [data-testid="stDecoration"],
  [data-testid="stStatusWidget"], [data-testid="stSidebar"],
  #MainMenu, footer {
    display: none !important;
  }
  [data-testid="stElementContainer"]:has(.simverse-css) {
    display: none !important;
  }
  [data-testid="stVerticalBlock"] { gap: 0 !important; }
  .block-container, [data-testid="stAppViewBlockContainer"],
  [data-testid="stMainBlockContainer"], section.main {
    padding: 0 !important;
    margin: 0 !important;
    max-width: none !important;
  }
  .stApp, [data-testid="stApp"] { background: #f8f1e5 !important; }
  iframe {
    display: block !important;
    width: 100% !important;
    height: 100vh !important;
    height: 100dvh !important;
    border: 0 !important;
  }
</style>
<div class="simverse-css"></div>
"""

st.set_page_config(
    page_title="SIMVERSE — Learn by playing",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(CHROME_CSS, unsafe_allow_html=True)

if hasattr(st, "iframe"):
    # Streamlit 1.68+ : embeds the local HTML file directly.
    st.iframe(INDEX_HTML, height="stretch", alt="SIMVERSE — Learn by playing")
else:
    # Older Streamlit: same result through the v1 components API.
    import streamlit.components.v1 as components

    components.html(INDEX_HTML.read_text(encoding="utf-8"), height=800, scrolling=True)
