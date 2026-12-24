from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from agent import agent, stream_agent_response, get_chat_history
from utils import generate_uuid

st.title("ShaneebGPT")   

if "btn_labels" not in st.session_state:
    st.session_state.btn_labels = {}

def create_new_thread(thread_id:str):
    st.session_state.thread_ids.append(thread_id)
    st.session_state.active_thread_id = thread_id

def update_active_thread_id(thread_id:str):
    st.session_state.active_thread_id = thread_id

with st.sidebar:
    st.button("New Chat", use_container_width=True, type="primary",
              on_click=create_new_thread, args=[generate_uuid()])
    side_container = st.container()

if 'thread_ids' not in st.session_state:
    st.session_state.thread_ids = [generate_uuid()] 
else:
    with side_container: 
        for thread_id in st.session_state.thread_ids[::-1]:
            if thread_id in st.session_state.btn_labels:
                label = st.session_state.btn_labels[thread_id]
            else:
                label = "Untitled"
            st.button(label, on_click=update_active_thread_id, args=[thread_id], use_container_width=True)

user_input = st.chat_input("User query")

main_container = st.container()
if "active_thread_id" not in st.session_state:
    st.session_state.active_thread_id = st.session_state.thread_ids[-1]
with main_container:
    chat_history = get_chat_history(agent, st.session_state.active_thread_id)
    for msg in chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

if user_input:
    try:
        if st.session_state.active_thread_id not in st.session_state.btn_labels:
            st.session_state.btn_labels[st.session_state.active_thread_id] = user_input[:30]
        with st.chat_message("human"):
            st.write(user_input)
        with st.chat_message("ai"):
            with st.spinner():
                st.write_stream(stream_agent_response(agent, user_input, st.session_state.active_thread_id))
                st.rerun()
    except Exception as e:
        st.error(f"Sorry, something went wrong! {e}")