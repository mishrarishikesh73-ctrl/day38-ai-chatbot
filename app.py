import streamlit as st

st.title("AI Chatbot 🤖")
st.write("Chat with your personal chatbot!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    text = user_input.lower()

    if "hello" in text or "hi" in text:
        response = "Hello bro! How can I help you?"

    elif "your name" in text:
        response = "I am your Python AI Chatbot."

    elif "python" in text:
        response = "Python is a popular programming language."

    elif "java" in text:
        response = "Java is an object-oriented programming language."

    elif "how are you" in text:
        response = "I am fine! What about you?"

    elif "bye" in text:
        response = "Goodbye bro! See you again."

    else:
        response = "Sorry, I don't understand. Try another question!"

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()