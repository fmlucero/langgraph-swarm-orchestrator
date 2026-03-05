from langchain_core.messages import HumanMessage
from src.graph.workflow import app
from src.graph.state import SwarmState

def print_stream(stream_event):
    """Utility to print the streaming output from the graph nicely"""
    for node_name, node_state in stream_event.items():
        print(f"\n[{node_name}] finished executing.")
        # Print the last message added to the state
        if "messages" in node_state and node_state["messages"]:
            print(f"-> {node_state['messages'][-1].content}")
        if "final_answer" in node_state:
            print("\n" + "="*50)
            print("📝 FINAL SYNTHESIS:")
            print("="*50)
            print(node_state["final_answer"])
            print("="*50 + "\n")

def main():
    print("="*50)
    print("🤖 LangGraph Swarm Orchestrator (Researcher + Editor)")
    print("="*50)
    print("Type 'exit' or 'quit' to close.")
    
    while True:
        user_input = input("\nEnter your research query: ")
        if user_input.lower() in ['exit', 'quit']:
            break
            
        print("\n⏳ Initializing Swarm...")
        
        # Initialize the global state
        initial_state: SwarmState = {
            "messages": [HumanMessage(content=user_input)],
            "research_needed": False,
            "research_data": "",
            "final_answer": ""
        }
        
        # Stream the execution of the graph
        for event in app.stream(initial_state):
            print_stream(event)

if __name__ == "__main__":
    main()
