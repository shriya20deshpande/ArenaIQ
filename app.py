import streamlit as st

st.set_page_config(
    page_title="ArenaIQ",
    page_icon="🏟️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🏟️ ArenaIQ")

st.markdown("""
# Welcome to ArenaIQ

### AI Smart Stadium & Tournament Operations Assistant

Use the navigation panel on the left to explore all features.

👈 Select a page from the sidebar.
""")

st.info(
    "This project demonstrates AI-powered stadium management, navigation, tournament operations, crowd intelligence, and fan assistance."
)