from langchain_tavily import TavilySearch
from dotenv import load_dotenv

from langchain_core.tools import tool
import requests
import os

load_dotenv()

tavily_search_tool = TavilySearch(
    max_results=3
)

TWELVE_DATA_API_KEY = os.getenv("TWELVE_DATA_API_KEY")

@tool
def get_stock_price(symbol: str):
    """
    Get realtime stock price of the given symbol (eg. AAPL, SNDK, etc.)
    """
    url = f"https://api.twelvedata.com/price?apikey={TWELVE_DATA_API_KEY}&symbol={symbol}&interval=1min"
    response = requests.get(url)
    
    return response.content