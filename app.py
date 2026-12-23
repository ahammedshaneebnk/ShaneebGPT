from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from agent import agent

st.title("ShaneebGPT")

user_input = st.text_input(label="User Query")

if user_input:
    try:
        response = agent.invoke({"messages":[{
            "role":"user",
            "content":user_input
        }]})
        st.write(response["messages"][-1].content[0]["text"])
    except Exception as e:
        st.error(f"Sorry, something went wrong! {e}")