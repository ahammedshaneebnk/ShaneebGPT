from langchain.agents import create_agent

from model import model

from tools.tavily_search_tool import tavily_search_tool
from tools.twelvedata_stock_price_tool import get_stock_price

from datetime import date

agent = create_agent(model=model,
                     tools=[tavily_search_tool, get_stock_price],
                     system_prompt=f"Today's date: {date.today().strftime("%B %d, %Y")}")

def stream_agent_response(agent, user_input):
    for response_chunk in agent.stream(
        {
            "messages":[
                {
                    "role": "user",
                    "content":user_input
                }
            ]
        },
        stream_mode="messages",
        version="v2"
    ):
        if response_chunk["type"] == "messages":
            # print(response_chunk, end="\n===============\n")
            output = response_chunk["data"][0].content
            if isinstance(output, list) and output:
                yield output[0]["text"]