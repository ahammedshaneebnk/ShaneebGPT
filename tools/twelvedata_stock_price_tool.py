from langchain_core.tools import tool
import requests
import os

@tool
def get_stock_price(symbol: str):
    """
    Get realtime stock price of the given symbol (eg. AAPL, SNDK, etc.)
    """
    TWELVE_DATA_API_KEY = os.getenv("TWELVE_DATA_API_KEY")
    url = f"https://api.twelvedata.com/price?apikey={TWELVE_DATA_API_KEY}&symbol={symbol}&interval=1min"
    response = requests.get(url)
    
    return response.content