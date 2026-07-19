import streamlit as st
from utils.loader import load_json

st.title("🚗 Parking")

parking = load_json("parking.json")

for p in parking:
    free = p["capacity"] - p["occupied"]

    st.metric(
        p["name"],
        f"{free} Free"
    )