import streamlit as st

st.set_page_config(page_title="Study Planner", page_icon="📅")

st.title("📅 SmartStudyAI - Study Planner")

st.write("Create your personalized study plan.")

st.markdown("---")

subject = st.selectbox(
    "Select Subject",
    [
        "DBMS",
        "Operating Systems",
        "Java",
        "Python",
        "Statistics",
        "Data Structures"
    ]
)

study_hours = st.slider(
    "How many hours can you study today?",
    1, 10, 2
)

difficulty = st.selectbox(
    "Difficulty Level",
    ["Easy", "Medium", "Hard"]
)

if st.button("Generate Study Plan"):
    st.success("Today's Study Plan")

    st.write(f"📚 Subject : {subject}")
    st.write(f"⏰ Study Hours : {study_hours}")
    st.write(f"🔥 Difficulty : {difficulty}")

    if difficulty == "Hard":
        st.warning("Spend extra time revising this subject.")
    elif difficulty == "Medium":
        st.info("Maintain regular practice.")
    else:
        st.success("Quick revision is enough.")