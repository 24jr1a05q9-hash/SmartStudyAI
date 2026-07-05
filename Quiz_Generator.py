import streamlit as st

st.set_page_config(page_title="Quiz Generator", page_icon="❓")

st.title("❓ AI Quiz Generator")

st.write("Test your knowledge with a quick quiz.")

st.markdown("---")

subject = st.selectbox(
    "Choose Subject",
    ["DBMS", "Operating Systems", "Java", "Python", "Statistics"]
)

if st.button("Generate Quiz"):

    st.subheader("Question 1")

    st.radio(
        "DBMS stands for",
        [
            "Database Management System",
            "Data Backup Management System",
            "Digital Management System",
            "None of the Above"
        ]
    )

    st.subheader("Question 2")

    st.radio(
        "Which language is used for database queries?",
        [
            "Python",
            "Java",
            "SQL",
            "HTML"
        ]
    )

    st.success("More AI-generated questions will be added in the next version.")