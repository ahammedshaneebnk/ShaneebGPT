from langchain.agents import create_agent

from model import model

from tools import tavily_search_tool

agent = create_agent(model=model, tools=[tavily_search_tool])

response = agent.invoke(
    {
        "messages":[
            {
                "role": "user",
                "content":"What is the latest news in Kerala? please summarize in 5 bullet points."
            }
        ]
    },
)

print(response["messages"][-1].content[0]["text"])