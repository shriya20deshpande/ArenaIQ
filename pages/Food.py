import streamlit as st
from utils.loader import load_json

st.title("🍔 Food Stalls")

food = load_json("food_stalls.json")

st.table(food)