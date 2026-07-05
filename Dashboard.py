import streamlit as st

st.set_page_config(page_title="Dashboard", page_icon="📊")

st.title("📊 SmartStudyAI Dashboard")

st.write("Welcome to SmartStudyAI!")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Subjects", "6")

with col2:
    st.metric("Study Hours Today", "3 hrs")

with col3:
    st.metric("Overall Progress", "35%")

st.markdown("---")

st.subheader("Today's Tasks")

st.checkbox("Study DBMS")
st.checkbox("Revise Java")
st.checkbox("Practice Statistics")
st.checkbox("Take AI Quiz")

st.markdown("---")

st.success("Keep learning! Every small step brings you closer to success. 🚀")