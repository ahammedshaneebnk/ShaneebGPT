from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from agent import agent, stream_agent_response, get_chat_history

st.title("ShaneebGPT")

if 'thread_id' not in st.session_state:
    st.session_state.thread_id = "thread-1"
else:
    chat_history = get_chat_history(agent, st.session_state.thread_id)
    for msg in chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

user_input = st.chat_input("User query")

if user_input:
    try:
        with st.chat_message("human"):
            st.write(user_input)
        with st.chat_message("ai"):
            with st.spinner():
                st.write_stream(stream_agent_response(agent, user_input, st.session_state.thread_id))
    except Exception as e:
        st.error(f"Sorry, something went wrong! {e}")