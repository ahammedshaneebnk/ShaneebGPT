from dotenv import load_dotenv

load_dotenv()

from tools.twelvedata_stock_price_tool import get_stock_price

print(get_stock_price.invoke({"symbol":"SNDK"}))