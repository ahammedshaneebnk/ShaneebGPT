from dotenv import load_dotenv

from langchain.agents import create_agent

from model import model

load_dotenv()

agent = create_agent(model=model)

result = agent.invoke(
    {
        "messages":[
            {
                "role": "user",
                "content":"Hello"
            }
        ]
    }
)

print(result["messages"][-1].content[0]["text"])