import logging
from langchain_core.tools import tool
from config import config

logger = logging.getLogger(__name__)

# If Tavily is configured, use it. Otherwise, use a simulated search.
# Tavily is an AI-optimized search engine often paired with LangChain.
try:
    if config.TAVILY_API_KEY:
        from langchain_community.tools.tavily_search import TavilySearchResults
        web_search_tool = TavilySearchResults(max_results=3)
        logger.info("Tavily Search Tool initialized successfully.")
    else:
        raise ValueError("No TAVILY_API_KEY")
except Exception as e:
    logger.warning("Falling back to Simulated Search Tool (Tavily not configured).")
    
    @tool
    def web_search_tool(query: str) -> str:
        """
        Simulates searching the web for current events or facts.
        """
        logger.info(f"Simulated tool called with query: {query}")
        return (
            f"Search results for '{query}':\n"
            "1. LLaMA-3 was released by Meta and features strong instruction tuning.\n"
            "2. LangGraph is an orchestration framework by LangChain for stateful, multi-actor applications.\n"
            "3. RAG systems benefit heavily from Agentic Workflows for query routing."
        )

# Export the tools array to bind to our LLM
tools = [web_search_tool]
