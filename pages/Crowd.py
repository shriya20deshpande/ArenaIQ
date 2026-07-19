import streamlit as st
from utils.loader import load_json

st.title("👥 Crowd Status")

crowd = load_json("crowd.json")

st.table(crowd)