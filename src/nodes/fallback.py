from tavily import TavilyClient
import os

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def web_search(state):
    results = client.search(state["question"])
    return {"documents": results["results"]}
