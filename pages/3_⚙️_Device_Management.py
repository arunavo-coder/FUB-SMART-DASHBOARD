import streamlit as st

st.set_page_config(
    page_title="Device Management - FUB BEMS",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Device Management")

st.write("""
Add, remove, or modify devices in the energy monitoring system.
Configure device settings and manage access controls.
""")

# This page would contain the device management functionality
# For simplicity, we're keeping all functionality in the main app.py
st.info("Navigate to the main page to manage devices.")