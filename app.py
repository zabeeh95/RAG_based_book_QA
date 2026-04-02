from constants import *
import ollama
import streamlit as st

from RAG_system import rag_system

st.title(" Books AI Assistant ")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

query = st.chat_input("Ask a question")

if query:

    st.session_state.messages.append({"role": "user", "content": query})

    with st.chat_message("user"):
        st.markdown(query)

    prompt = rag_system(query)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        stream = ollama.chat(model=LARGE_LLM,
                             messages=[{"role": "user", "content": prompt}],
                             stream=True)

        for chunk in stream:
            token = chunk.get("message", {}).get("content", "")
            full_response += token
            message_placeholder.markdown(full_response + "▌")

        message_placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
