from langchain_community.tools.tavily_search import TavilySearchResults
from config import TAVILY_API_KEY, MAX_SEARCH_RESULTS

def create_search_tool():
    """Create Tavily search tool with error handling"""
    try:
        return TavilySearchResults(
            api_key=TAVILY_API_KEY,
            max_results=MAX_SEARCH_RESULTS,
            search_depth="advanced",
            include_answer=True,
            include_raw_content=False,
            include_domains=[],
            exclude_domains=[]
        )
    except Exception as e:
        raise ValueError(f"Failed to initialize search tool: {str(e)}")

search_tool = create_search_tool()
