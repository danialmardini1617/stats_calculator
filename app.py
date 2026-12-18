import streamlit as st

st.title("Grade Calculator")

st.write("Calculate your percentage on an exam.")

score = st.number_input(
    "Enter your score:",
    min_value=0.0,
    value=17.0
)

total = st.number_input(
    "Enter the maximum possible score:",
    min_value=1.0,
    value=20.0
)

if st.button("Calculate"):

    if score > total:
        st.error("Your score cannot exceed the maximum.")

    else:
        percentage = (score / total) * 100

        st.success(f"Your grade is {percentage:.2f}%")

        if percentage >= 60:
            st.balloons()
