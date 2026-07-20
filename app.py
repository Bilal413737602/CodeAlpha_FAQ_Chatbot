import streamlit as st

from chatbot import get_answer

st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI FAQ Chatbot")

st.write(
    "Ask any question related to our online store."
)

question = st.text_input(
    "Enter your question:"
)

if st.button("Ask"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        answer = get_answer(question)

        st.success(answer)