import os
from dotenv import load_dotenv

# Load variables from .env if present
load_dotenv()

class Config:
    # LLM Settings (We'll default to a HuggingFace API, but Groq/OpenAI are functionally identical for LangChain)
    HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY", "")
    LLM_MODEL = os.getenv("LLM_MODEL", "meta-llama/Meta-Llama-3-8B-Instruct")
    
    # LangSmith Tracing (Crucial for production Agent Observability)
    LANGCHAIN_TRACING_V2 = os.getenv("LANGCHAIN_TRACING_V2", "false").lower() == "true"
    LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY", "")
    LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT", "Swarm-Orchestrator")

    # Tavily for Search (Optional but recommended for the Researcher)
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

config = Config()
