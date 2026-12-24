import streamlit as st
from groq import Groq

st.title("AI Quiz Generator")

key= "gsk-84255"

model= "gemini-neon"

api_key = st.text_input("Enter your Gemini key:")

col1, col2 = st.columns(2)
with col1:
    num_questions = st.number_input(
        "Number of Questions:",
        min_value=1,
        max_value=20,
        value=5,
        step=1,
    )
with col2:
    topic = st.text_input("Enter Topic (e.g., Python loops):")

col3, col4 = st.columns(2)
with col3:
    difficulty = st.selectbox(
        "Difficulty Level:",
        options=["Easy", "Medium", "Hard"],
    )


with col4:
    question_type = st.selectbox(
        "Type of Questions:",
        options=[
            "Multiple Choice",
            "Essay",
            "True or False",
            "Fill in the Blank",
            "Mixed",
        ]
    )

st.button("Generate Quiz")
