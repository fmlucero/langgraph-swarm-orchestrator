import logging
from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.messages import HumanMessage, SystemMessage
from src.graph.state import SwarmState
from config import config

logger = logging.getLogger(__name__)

# Initialize the LLM (Editor doesn't need tools, just synthesis capability)
try:
    llm = HuggingFaceEndpoint(
        repo_id=config.LLM_MODEL,
        huggingfacehub_api_token=config.HUGGINGFACE_API_KEY,
        max_new_tokens=512,
        temperature=0.4 # Higher temperature for better writing style
    )
except Exception as e:
    logger.error(f"Failed to load LLM for Editor: {e}")
    llm = None


def editor_node(state: SwarmState) -> dict:
    """
    The Editor takes raw research data and formats it into a 
    professional, easy-to-read final answer.
    """
    logger.info("--- EDITOR NODE ---")
    
    research_content = state.get("research_data", "")
    
    if not research_content:
        return {"final_answer": "No research data was provided to the Editor."}

    system_prompt = SystemMessage(content=(
        "You are an expert Editor. Your job is to take raw research notes and "
        "turn them into a cohesive, professional, and well-structured final answer. "
        "Do not hallucinate any facts not present in the research notes."
    ))

    user_prompt = HumanMessage(content=f"Raw Research Notes:\n{research_content}\n\nPlease synthesize this.")
    
    if llm:
        try:
            # Generate the cohesive response
            response = llm.invoke([system_prompt, user_prompt])
            return {
                "messages": [HumanMessage(content=f"Editor: Compilation complete.")],
                "final_answer": response
            }
        except Exception as e:
            logger.error(f"LLM Editor failed: {e}")
            return {"final_answer": f"Editor failed to synthesize: {e}"}
    else:
        return {
            "messages": [HumanMessage(content="Editor: System running in mock mode. Synthesis complete.")],
            "final_answer": f"**Mock Synthesis:**\nBased on the research: {research_content}"
        }
