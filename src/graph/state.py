from typing import Annotated, TypedDict
import operator

# The State represents the memory passed between all agents in the LangGraph
class SwarmState(TypedDict):
    # The message history, appended to by each agent
    messages: Annotated[list[dict], operator.add]
    
    # Specific keys for routing logic
    research_needed: bool
    research_data: str
    final_answer: str
