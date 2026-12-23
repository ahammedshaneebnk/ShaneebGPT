from dotenv import load_dotenv
load_dotenv()

from agent import agent, stream_agent_response
from langchain_core.messages import AIMessage, HumanMessage

user_query1 = HumanMessage("Hi, my name is Shaneeb")
ai_response1 = ""
for chunk in stream_agent_response(agent, [user_query1]):
    #print(chunk, end='', flush=True)
    ai_response1 += chunk
ai_response1 = AIMessage(ai_response1)
user_query2 = HumanMessage("What's my name?")
ai_response2 = ""
for chunk in stream_agent_response(agent, [user_query1, ai_response1, user_query2]):
    #print(chunk, end='', flush=True)
    ai_response2 += chunk
ai_response2 = AIMessage(ai_response2)
print(ai_response2)
