
import streamlit as st

st.title("Creative Writing Activity ✍️")

st.write("Welcome to the Creative Writing Practice App! Choose a writing prompt and write your response below.")

prompt = st.selectbox(
    "Choose a writing prompt:",
    [
        "Write about a memorable day at school.",
        "Imagine you found a magic key. What happens next?",
        "Describe a place that makes you feel happy.",
        "Write a short story about a hero with an unexpected power.",
    ]
)

st.subheader("Your Writing Space 📝")
text = st.text_area("Start writing here...")

if st.button("Submit"):
    st.success("Great job! Keep practicing your writing skills!")
