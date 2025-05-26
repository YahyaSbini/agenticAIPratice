from langchain_community.tools.tavily_search import TavilySearchResults

def get_linkedin_url_tavily(name:str):
    """seraching for LinkedIn Profile"""
    search = TavilySearchResults()
    res = search.run(f"{name}")
    return res
