from langchain.agents import create_agent

from model import model

from tools import tavily_search_tool, get_stock_price

agent = create_agent(model=model,
                     tools=[tavily_search_tool,
                            get_stock_price])