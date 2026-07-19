import streamlit as st

st.title("🏠 Home")

st.write("Welcome to ArenaIQ!")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Visitors", "12,450")

with col2:
    st.metric("Parking", "72%")

with col3:
    st.metric("Crowd", "Medium")

st.divider()

st.subheader("Features")

features = [
    "🧭 Smart Navigation",
    "🍔 Food Recommendations",
    "🚗 Parking Assistant",
    "👥 Crowd Intelligence",
    "🏆 Tournament Operations",
    "🚑 Emergency Support",
    "📊 Analytics Dashboard"
]

for feature in features:
    st.success(feature)