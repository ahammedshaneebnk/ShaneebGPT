from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from agent import agent, stream_agent_response, get_chat_history
from utils import generate_uuid

from db import sqlite_checkpointer, get_sqlite_thread_ids
from agent import get_first_msg

st.title("ShaneebGPT")   

thread_ids = get_sqlite_thread_ids(sqlite_checkpointer)

def update_active_thread_id(thread_id:str):
    st.session_state.active_thread_id = thread_id

with st.sidebar:
    st.button("New Chat", use_container_width=True, type="primary",
              on_click=update_active_thread_id, args=[generate_uuid()])
    side_container = st.container()

if thread_ids == [] or ("active_thread_id" not in st.session_state):
    update_active_thread_id(generate_uuid())
else:
    with side_container: 
        for thread_id in thread_ids:
            first_msg = get_first_msg(agent, thread_id)
            label = first_msg[:40] if first_msg else 'Untitled'
            st.button(label, on_click=update_active_thread_id, args=[thread_id], use_container_width=True)

user_input = st.chat_input("User query")

main_container = st.container()
with main_container:
    chat_history = get_chat_history(agent, st.session_state.active_thread_id)
    for msg in chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

if user_input:
    try:
        with st.chat_message("human"):
            st.write(user_input)
        with st.chat_message("ai"):
            with st.spinner():
                st.write_stream(stream_agent_response(agent, user_input, st.session_state.active_thread_id))
                st.rerun()
    except Exception as e:
        st.error(f"Sorry, something went wrong! {e}")