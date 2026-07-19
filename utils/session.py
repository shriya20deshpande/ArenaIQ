import streamlit as st


def initialize_session():
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "👋 Welcome to ArenaIQ! I'm your Smart Stadium Assistant."
            }
        ]

    if "context" not in st.session_state:
        st.session_state.context = {
            "intent": None,
            "food_type": None,
            "budget": None,
            "gate": None
        }