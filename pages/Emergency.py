import streamlit as st
from utils.loader import load_json

st.title("🚑 Emergency")

st.table(load_json("emergency.json"))