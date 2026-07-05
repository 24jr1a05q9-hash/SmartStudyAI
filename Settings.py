import streamlit as st

st.set_page_config(page_title="Settings", page_icon="⚙️")

st.title("⚙️ Settings")

st.write("Configure your SmartStudyAI preferences.")

st.markdown("---")

name = st.text_input("Student Name")

goal = st.selectbox(
    "Daily Study Goal",
    ["1 Hour", "2 Hours", "3 Hours", "4 Hours", "5 Hours"]
)

theme = st.radio(
    "Theme",
    ["Light", "Dark"]
)

if st.button("Save Settings"):
    st.success("Settings saved successfully!")