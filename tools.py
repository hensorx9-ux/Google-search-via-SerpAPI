import os
from smolagents import tool
from serpapi import GoogleSearch
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

@tool
def google_search(query: str) -> str:
    """
    A tool that performs a live google search via SerpAPI and returns a summary of the top organic results.

    Args:
        query: The search engine query string.
    """
    # 1. Fixed typo from gentenv to getenv
    serp_key = os.getenv("SERPAPI_API_KEY")
    if not serp_key:
        return "Error: SERPAPI_API_KEY is missing from the environment configuration."
    
    params = {
        "engine": "google",
        "q": query,
        "api_key": serp_key
    }
    
    try:
        # 2. Unified variable name to 'search'
        search = GoogleSearch(params)
        results = search.get_dict()

        if "organic_results" not in results:
            return "No results found for this query."
        
        snippets = []
        # Pulling the top 3 results keeps our context usage tightly optimized
        # 3. Fixed loop variable mismatch (item vs items)
        for item in results["organic_results"][:3]:
            snippets.append(f"- {item.get('title')}: {item.get('snippet')}\nlink: {item.get('link')}")

        return "\n\n".join(snippets)
    except Exception as e:
        return f"Search failed with error: {str(e)}"