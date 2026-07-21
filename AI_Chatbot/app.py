import streamlit as st

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Chatbot")

st.write("Welcome to my first Generative AI Chatbot!")

user_input = st.text_input("Enter your message")

if st.button("Send"):
    st.success(f"You typed: {user_input}")