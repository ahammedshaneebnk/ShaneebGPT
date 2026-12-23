from langchain.agents import create_agent

from model import model

from tools import tavily_search_tool

agent = create_agent(model=model, tools=[tavily_search_tool])

for response_chunk in agent.stream(
    {
        "messages":[
            {
                "role": "user",
                "content":"What is the latest news in Kerala? please summarize in 5 bullet points."
            }
        ]
    },
    stream_mode="messages",
    version="v2"
):
    if response_chunk["type"] == "messages":
        output = response_chunk["data"][0].content
        if isinstance(output, list) and output:
            print(output[0]["text"],'')