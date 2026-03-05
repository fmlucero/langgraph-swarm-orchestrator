import logging
from langgraph.graph import StateGraph, END
from src.graph.state import SwarmState
from src.agents.researcher import researcher_node
from src.agents.editor import editor_node
from src.tools.search_tool import web_search_tool

logger = logging.getLogger(__name__)

# Initialize the Graph with our typed State memory
workflow = StateGraph(SwarmState)

# Define our Agent Nodes
workflow.add_node("Researcher", researcher_node)
workflow.add_node("Editor", editor_node)

# In a more advanced setup, you'd add a "ToolNode" that LangGraph natively calls.
# Here, we do a simplified custom tool node to keep dependencies light.
def custom_tool_executor(state: SwarmState) -> dict:
    """
    Acts on behalf of the Researcher if a search was requested.
    """
    logger.info("--- TOOL EXECUTOR NODE ---")
    # Take the last message from the researcher (or the whole context)
    query = state.get("research_data", "")
    
    # Execute tool
    logger.info(f"Executing web search for: {query}")
    tool_result = web_search_tool.invoke(query)
    
    return {"research_data": f"Tool Output:\n{tool_result}\n\n" + query}

workflow.add_node("ToolExecutor", custom_tool_executor)

# --- Routing Logic (Edges) ---

# 1. Start always goes to the Researcher
workflow.set_entry_point("Researcher")

# 2. Conditional Routing: Decide what to do after the Researcher 
def router(state: SwarmState):
    if state.get("research_needed", False):
        return "ToolExecutor"
    return "Editor"

workflow.add_conditional_edges(
    "Researcher",
    router,
    {
        "ToolExecutor": "ToolExecutor",
        "Editor": "Editor"
    }
)

# 3. Tool always goes back to the Editor
workflow.add_edge("ToolExecutor", "Editor")

# 4. Editor finishes the workflow
workflow.add_edge("Editor", END)

# Compile the final application
app = workflow.compile()
logger.info("LangGraph Swarm Orchestrator compiled successfully.")
