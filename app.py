from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from agent import agent, stream_agent_response

from langchain_core.messages import AIMessage, HumanMessage

st.title("ShaneebGPT")

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
else:
    for msg in st.session_state.chat_history:
        role = "user" if isinstance(msg, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.write(msg.content)

user_input = st.chat_input("User query")

if user_input:
    try:
        st.session_state.chat_history.append(HumanMessage(user_input))
        with st.chat_message("user"):
            st.write(user_input)
        with st.chat_message("assistant"):
            with st.spinner():
                st.session_state.chat_history.append(AIMessage(st.write_stream(stream_agent_response(agent, st.session_state.chat_history))))
    except Exception as e:
        st.error(f"Sorry, something went wrong! {e}")