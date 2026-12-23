from langchain.agents import create_agent

from model import model

agent = create_agent(model=model)

for response_chunk in agent.stream(
    {
        "messages":[
            {
                "role": "user",
                "content":"generate a 100 words summary of AI"
            }
        ]
    },
    stream_mode="messages",
    version="v2"
):
    if response_chunk["type"] == "messages":
        if l:=response_chunk["data"][0].content:
            print(l[0]["text"],end='')