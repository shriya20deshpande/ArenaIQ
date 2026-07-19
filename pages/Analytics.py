import streamlit as st

st.title("📊 Analytics")

st.metric("Attendance", "12,450")
st.metric("Food Orders", "2,340")
st.metric("Parking Usage", "72%")

st.bar_chart({
    "Gate 1": 120,
    "Gate 2": 210,
    "Gate 3": 180,
    "Gate 4": 95
})