import logging
from typing import List, Dict
from duckduckgo_search import DDGS

logger = logging.getLogger(__name__)

class WebSearchTool:
    """
    Advanced Web Search tool for the MiMo Research Assistant.
    Utilizes DuckDuckGo for real-time information retrieval.
    """
    
    def __init__(self, max_results: int = 5):
        self.max_results = max_results

    async def search(self, query: str) -> List[Dict[str, str]]:
        """
        Performs an asynchronous web search and returns snippets.
        """
        logger.info(f"Searching for: {query}")
        results = []
        try:
            with DDGS() as ddgs:
                ddgs_gen = ddgs.text(query, max_results=self.max_results)
                for r in ddgs_gen:
                    results.append({
                        "title": r.get("title", ""),
                        "link": r.get("href", ""),
                        "snippet": r.get("body", "")
                    })
            return results
        except Exception as e:
            logger.error(f"Search error: {e}")
            return [{"error": str(e)}]

    def format_results(self, results: List[Dict[str, str]]) -> str:
        """
        Formats search results into a clean string for the LLM context.
        """
        formatted = ""
        for i, res in enumerate(results, 1):
            formatted += f"[{i}] {res['title']}\nURL: {res['link']}\nSnippet: {res['snippet']}\n\n"
        return formatted
