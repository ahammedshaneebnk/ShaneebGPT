from langchain.agents import create_agent

from model import model

from tools import tavily_search_tool, get_stock_price

agent = create_agent(model=model,
                     tools=[tavily_search_tool,
                            get_stock_price])

try:
    for response_chunk in agent.stream(
        {
            "messages":[
                {
                    "role": "user",
                    "content":"What is the latest stock price of nvidia? what's the latest news?"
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
                print(output[0]["text"],'')

except Exception as e:
    print(e)