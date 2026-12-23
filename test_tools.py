from tools import tavily_search_tool

search_results = tavily_search_tool.invoke("What is the latest news in Kerala?")
for result in search_results["results"]:
    print(result, end="\n=========\n")