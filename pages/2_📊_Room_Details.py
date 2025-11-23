import streamlit as st

st.set_page_config(
    page_title="Room Details - FUB BEMS",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Room Details")

st.write("""
View detailed energy consumption data for individual rooms.
Monitor real-time power usage, set schedules, and analyze historical trends.
""")

# This page would contain the room details functionality
# For simplicity, we're keeping all functionality in the main app.py
st.info("Navigate to the main page to view room details.")