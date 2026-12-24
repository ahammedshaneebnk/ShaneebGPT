from dotenv import load_dotenv
load_dotenv()

from agent import agent, stream_agent_response, get_chat_history
from langchain_core.messages import AIMessage, HumanMessage

thread_id = "thread-1"
user_query1 = "Hi, my name is Shaneeb"
ai_response1 = ""
for chunk in stream_agent_response(agent, user_query1, thread_id):
    #print(chunk, end='', flush=True)
    ai_response1 += chunk
ai_response1 = AIMessage(ai_response1)
user_query2 = "What's my name?"
ai_response2 = ""
for chunk in stream_agent_response(agent, user_query2, thread_id):
    #print(chunk, end='', flush=True)
    ai_response2 += chunk
ai_response2 = AIMessage(ai_response2)
#print(ai_response2)
for msg in get_chat_history(agent, thread_id):
    print(msg)