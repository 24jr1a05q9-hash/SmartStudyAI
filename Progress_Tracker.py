import streamlit as st

st.set_page_config(page_title="Progress Tracker", page_icon="📈")

st.title("📈 Progress Tracker")

st.write("Track your learning progress and exam preparation.")

st.markdown("---")

st.subheader("Overall Progress")

progress = 35

st.progress(progress)

st.write(f"Current Progress : {progress}%")

st.markdown("---")

st.subheader("Subject Progress")

st.write("📚 DBMS : 60%")
st.progress(60)

st.write("💻 Java : 40%")
st.progress(40)

st.write("🖥️ Operating Systems : 30%")
st.progress(30)

st.write("📊 Statistics : 20%")
st.progress(20)

st.markdown("---")

st.info("AI Recommendation: Focus more on Statistics and Operating Systems this week.")