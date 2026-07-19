import streamlit as st
from services.navigation import get_route
from utils.loader import load_json

st.title("🗺️ Smart Navigation")

stadium = load_json("stadium.json")
locations = stadium["nodes"]

start = st.selectbox("Current Location", locations)
destination = st.selectbox("Destination", locations, index=1)

if st.button("Find Route"):
    route = get_route(start, destination)

    if route:
        st.success("Route Found!")

        st.write("### Route")
        st.write(" ➜ ".join(route["path"]))

        st.metric("Distance", f"{route['distance']} meters")
        st.metric("Walking Time", f"{route['time']} minutes")
    else:
        st.error("No route found.")