from langchain.agents import create_agent
from langchain.messages import HumanMessage

from model import model

from tools.tavily_search_tool import tavily_search_tool
from tools.twelvedata_stock_price_tool import get_stock_price

from datetime import date

from db import sqlite_checkpointer

agent = create_agent(model=model,
                     tools=[tavily_search_tool, get_stock_price],
                     system_prompt=f"Today's date: {date.today().strftime("%B %d, %Y")}",
                     checkpointer=sqlite_checkpointer)

def stream_agent_response(agent, user_msg:str, thread_id):
    for response_chunk in agent.stream(
        {
            "messages":[HumanMessage(user_msg)]
        },
        {
            "configurable":{"thread_id":thread_id}
        },
        stream_mode="messages",
        version="v2"
    ):
        if response_chunk["type"] == "messages":
            # yield response_chunk
            output = response_chunk["data"][0].content
            if isinstance(output, list) and output:
                yield output[0]["text"]

def get_chat_history(agent, thread_id):
    chat_history = []
    config = {"configurable":{"thread_id":thread_id}}
    state = agent.get_state(config)
    if state.values:
        msg_history = state.values["messages"]
        for msg in msg_history:
            msg_dict = {"role":msg.type, "content":msg.content}
            if isinstance(msg.content, list) and msg.content != []:
                msg_dict["content"] = msg.content[0]["text"]
            if msg_dict["content"] and (msg_dict["role"] == "human" or msg_dict["role"] == "ai"):
                chat_history.append(msg_dict)
    return chat_history

def get_first_msg(agent, thread_id):
    chat_history = get_chat_history(agent, thread_id)
    if chat_history == []:
        return None
    return chat_history[0]["content"]