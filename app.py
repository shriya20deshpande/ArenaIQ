import streamlit as st

st.set_page_config(
    page_title="ArenaIQ",
    page_icon="🏟️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Header
# -----------------------------

st.title("🏟️ ArenaIQ")

st.caption("AI Smart Stadium & Tournament Operations Assistant")

st.divider()

# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.header("ArenaIQ")

    role = st.selectbox(
        "Select Your Role",
        [
            "Spectator",
            "Organizer",
            "Player",
            "Staff"
        ]
    )

    st.divider()

    st.success(f"Current Role: {role}")

# -----------------------------
# Main Layout
# -----------------------------

col1, col2 = st.columns([2,1])

with col1:

    st.subheader("Welcome!")

    st.write(
        """
ArenaIQ is your AI-powered assistant for smart stadiums and tournament operations.

It can help with:

- Stadium Navigation
- Food Recommendations
- Parking
- Crowd Monitoring
- Accessibility
- Emergency Assistance
- Tournament Scheduling
- Match Information
        """
    )

with col2:

    st.metric(
        "Active Users",
        "12,450"
    )

    st.metric(
        "Crowd Level",
        "Medium"
    )

    st.metric(
        "Parking",
        "72%"
    )

st.divider()

st.subheader("💬 AI Assistant")

user_input = st.text_input(
    "Ask ArenaIQ anything..."
)

if user_input:

    st.info(f"You asked: {user_input}")

    st.success(
        "AI integration coming in the next step!"
    )