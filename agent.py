from langchain.agents import create_agent

from model import model

from tools.tavily_search_tool import tavily_search_tool
from tools.twelvedata_stock_price_tool import get_stock_price

from datetime import date

agent = create_agent(model=model,
                     tools=[tavily_search_tool, get_stock_price],
                     system_prompt=f"Today's date: {date.today().strftime("%B %d, %Y")}")