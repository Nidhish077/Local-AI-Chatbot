import streamlit as st
import ollama

st.set_page_config(page_title="Local AI Chatbot", page_icon="🤖", layout="wide")

st.title("🤖 Local AI Chatbot")
st.caption("Run AI models locally with Ollama")

with st.sidebar:
    st.header("Settings")

    model = st.selectbox(
        "Model",
        ["llama3", "mistral", "gemma3"]
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = ollama.chat(
                    model=model,
                    messages=st.session_state.messages
                )

                reply = response["message"]["content"]

            except Exception as e:
                reply = f"Error: {e}"

            st.markdown(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
