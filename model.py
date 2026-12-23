from langchain.chat_models import init_chat_model

from dotenv import load_dotenv

load_dotenv()

#model = init_chat_model("google_genai:gemini-4-hydrogen")
model = init_chat_model("google_genai:gemini-3.5-flash-lite")