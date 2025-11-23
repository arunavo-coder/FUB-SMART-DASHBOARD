import streamlit as st

st.set_page_config(
    page_title="Building Overview - FUB BEMS",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Building Overview")

st.write("""
This page provides an overview of energy consumption across the entire FUB building.
Select a floor to view room-specific information or check the overall building metrics.
""")

# This page would contain the building overview functionality
# For simplicity, we're keeping all functionality in the main app.py
st.info("Navigate to the main page to view the building overview.")