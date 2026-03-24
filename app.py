import streamlit as st

st.title("🎓 Student Marks Analyzer")

math = st.number_input("Math Marks", 0, 100)
science = st.number_input("Science Marks", 0, 100)
english = st.number_input("English Marks", 0, 100)

if st.button("Calculate"):
    total = math + science + english
    percentage = total / 3

    st.subheader("Results")
    st.write("Total:", total)
    st.write("Percentage:", percentage)

    if percentage >= 90:
        st.success("Grade: A")
    elif percentage >= 70:
        st.info("Grade: B")
    else:
        st.warning("Grade: C")

    st.bar_chart({
        "Marks": [math, science, english]
    })
