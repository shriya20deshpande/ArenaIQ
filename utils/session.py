import streamlit as st


def initialize_session():
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "👋 Hi! I'm ArenaIQ. I can help you with navigation, food, parking, crowd updates, tournaments, and emergencies."
            }
        ]