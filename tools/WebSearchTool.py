
import wikipedia
import requests
from langchain.tools import Tool

# Option A: Wikipedia
wikipedia.set_lang("en")
wikipedia.API_URL = "https://en.wikipedia.org/w/api.php"

def web_search_wiki(query):
    page = wikipedia.search(query,results=3)
    res = "\n".join(wikipedia.summary(page[i],sentences=5) for i in range(3))
    return res

WebSearchTool_Wiki = Tool.from_function(
    func=web_search_wiki,
    name="WebSearchTool",
    description=
    """
        If there is not context present, Searches the web to retrieve missing context.
        Input : user query
    """
)

# Option B: Tavily
def web_search_tavily(query):
    res = requests.post(
        "https://api.tavily.com/search",
        headers={"Authorization": "Bearer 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"},
        json={"query": query}
    )
    result_string = "\n".join(res.json()["results"][i]["content"] for i in range(3))
    return result_string

WebSearchTool_Tavily = Tool.from_function(
    func=web_search_tavily,
    name="WebSearchTool",
    description=
    """
        If there is not context present, Searches the web to retrieve missing context.
        Input : user query 
    """
)