import streamlit as st

st.title("🏟️ ArenaIQ")

st.markdown("""
## AI Smart Stadium & Tournament Operations Assistant

### Features
- 💬 AI Assistant
- 🗺️ Smart Navigation
- 🍔 Food Recommendations
- 🚗 Parking Status
- 👥 Crowd Monitoring
- 🚑 Emergency Assistance
- 🏆 Tournament Schedule
- 📊 Analytics

Use the sidebar to explore each module.
""")

col1, col2, col3 = st.columns(3)

col1.metric("Visitors", "12,450")
col2.metric("Parking", "72%")
col3.metric("Crowd", "Medium")