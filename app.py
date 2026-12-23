from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from agent import agent, stream_agent_response

st.title("ShaneebGPT")

user_input = st.text_input(label="User Query")

if user_input:
    try:
        with st.spinner():
            st.write_stream(stream_agent_response(agent, user_input))
    except Exception as e:
        st.error(f"Sorry, something went wrong! {e}")