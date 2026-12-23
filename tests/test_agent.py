from dotenv import load_dotenv
load_dotenv()

from agent import agent, stream_agent_response

user_query = "What's the latest news in Kerala?"

for chunk in stream_agent_response(agent, user_query):
    print(chunk, end='', flush=True)