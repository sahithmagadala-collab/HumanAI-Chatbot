import streamlit as st
import ollama

st.set_page_config(
    page_title="HumanAI Chatbot",
    page_icon="🤖"
)

st.title("🤖 HumanAI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a friendly and intelligent AI assistant."
        }
    ]

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.write(message["content"])

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    response = ollama.chat(
        model="llama3",
        messages=st.session_state.messages
    )

    reply = response["message"]["content"]

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.write(reply)