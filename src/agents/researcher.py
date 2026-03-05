import logging
from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.messages import HumanMessage, SystemMessage
from src.tools.search_tool import tools
from src.graph.state import SwarmState
from config import config

logger = logging.getLogger(__name__)

# Initialize the LLM (Simulating a local or cloud HuggingFace deployment)
try:
    llm = HuggingFaceEndpoint(
        repo_id=config.LLM_MODEL,
        huggingfacehub_api_token=config.HUGGINGFACE_API_KEY,
        max_new_tokens=512,
        temperature=0.1
    )
    # Bind the tools to the LLM so it knows it can call them
    # Note: Tool calling strictly depends on the model's instruction tuning.
    # LLaMA-3 handles it well, but explicitly binding is required in LangChain.
    # For HF Endpoints, tool binding is sometimes experimental, we'll try to bind or simulate.
    if hasattr(llm, "bind_tools"):
        llm_with_tools = llm.bind_tools(tools)
    else:
        llm_with_tools = llm
        logger.warning("Selected LLM does not natively support bind_tools. Fallback to basic generation.")
except Exception as e:
    logger.error(f"Failed to load LLM: {e}")
    llm_with_tools = None


def researcher_node(state: SwarmState) -> dict:
    """
    The Researcher analyzes the user's input.
    If it lacks knowledge, it invokes a search tool.
    Otherwise, it produces raw data for the Editor.
    """
    logger.info("--- RESEARCHER NODE ---")
    
    messages = state.get("messages", [])
    if not messages:
        return {"messages": []}

    system_prompt = SystemMessage(content=(
        "You are an expert Research Assistant. Your goal is to gather facts. "
        "If the user asks about current events, use the search tool. "
        "Output ONLY raw facts, no pleasantries."
    ))

    # We send the history to the LLM
    prompt_messages = [system_prompt] + messages
    
    if llm_with_tools:
        try:
            # Generate the response
            response = llm_with_tools.invoke(prompt_messages)
            
            # Simple heuristic: If the LLM output suggests it needs research but didn't trigger a tool natively
            needs_research = "search" in response.lower() or "look up" in response.lower()
            
            return {
                "messages": [HumanMessage(content=f"Researcher: {response}")],
                "research_data": response,
                "research_needed": needs_research
            }
        except Exception as e:
            logger.error(f"LLM Generation failed: {e}")
            return {"messages": [HumanMessage(content="Researcher: Failed to generate research.")]}
    else:
        return {
            "messages": [HumanMessage(content="Researcher: System running in mock mode. Research complete.")],
            "research_data": "Mock data: LLaMA-3 is powerful.",
            "research_needed": False
        }
