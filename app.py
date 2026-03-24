%%writefile app.py
import plotly.express as px
import pandas as pd
import streamlit as st
st.set_page_config(page_title="Student Analyzer", layout="centered")

st.title("🎓 Student Performance Analyzer")
st.markdown("Analyze marks, percentage, and performance instantly")

name = st.text_input("Enter Student Name")

col1, col2, col3 = st.columns(3)

with col1:
    math = st.number_input("Math", 0, 100)
with col2:
    science = st.number_input("Science", 0, 100)
with col3:
    english = st.number_input("English", 0, 100)

if st.button("Analyze"):
    data = {
    "Subject": ["Math", "Science", "English"],
    "Marks": [math, science, english]
     }

    df = pd.DataFrame(data)
    total = math + science + english
    percentage = total / 3

    st.subheader(f"Results for {name if name else 'Student'}")

    st.metric("Total Marks", total)
    st.metric("Percentage", f"{percentage:.2f}%")

    # Grade logic
    if percentage >= 90:
        grade = "A"
        st.success("Excellent Performance 🔥")
    elif percentage >= 70:
        grade = "B"
        st.info("Good, but can improve 👍")
    else:
        grade = "C"
        st.warning("Needs Improvement ⚠️")
    

    # Weak subject insight
    marks_dict = {"Math": math, "Science": science, "English": english}
    weakest = min(marks_dict, key=marks_dict.get)

    st.write(f"📉 Weakest Subject: **{weakest}**")
    #bar chart
    st.subheader("📊 Marks Comparison")

    fig_bar = px.bar(df, x="Subject", y="Marks", color="Subject", text="Marks")
    st.plotly_chart(fig_bar)
    #pie chart
    st.subheader("🥧 Marks Distribution")

    fig_pie = px.pie(df, names="Subject", values="Marks", hole=0.3)
    st.plotly_chart(fig_pie)

    #line plot
    st.subheader("📈 Performance Trend")

    fig_line = px.line(df, x="Subject", y="Marks", markers=True)
    st.plotly_chart(fig_line)
