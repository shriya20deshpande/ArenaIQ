import streamlit as st
from utils.loader import load_json

st.title("🏆 Tournament")

matches = load_json("schedule.json")

st.table(matches)