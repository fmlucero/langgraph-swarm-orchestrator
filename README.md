# LangGraph Agentic Swarm Orchestrator 🧠🕸️

This repository demonstrates advanced LLM engineering by implementing a stateful, multi-agent AI system (a "Swarm") using **LangGraph**, **LangChain**, and open-source models (LLaMA-3). 

It moves beyond linear prompt chaining into dynamic "System 2" thinking, where AI agents autonomously decide when to use external tools, route their own workflows, and collaborate to synthesize final outputs.

## 🌟 Key Features

### 1. Multi-Agent Orchestration (LangGraph)
Uses `StateGraph` to manage a shared memory state (`SwarmState`) across multiple execution nodes. 
- **The Researcher:** Analyzes queries, determines if external data is needed, and invokes tools autonomously.
- **The Editor:** Takes raw scraped facts from the Researcher and synthesizes them into professional, unified reports without hallucinating.

### 2. Autonomous Tool Calling (Function Calling)
Implements dynamic `@tool` bindings (e.g., `TavilySearchResults`). The open-source model must decide *if* and *when* to halt generation to request a function execution, process the JSON result, and resume generation.

### 3. Production First Observability
The system is built to integrate natively with **LangSmith**. By simply providing an API key, every graph execution is traced:
- Step-by-step latency and token usage.
- Visualization of cyclic loops and conditional edge routing.
- Exact payloads sent and received by the external Tool calls.

## 🏗️ Repository Structure

```text
├── main.py                   # CLI Entrypoint for Swarm Interaction
├── config.py                 # Environment and Tracing Variables
├── requirements.txt          # Explicit ML dependencies
└── src/
    ├── graph/
    │   ├── state.py          # TypedDict global Swarm memory
    │   └── workflow.py       # LangGraph Nodes and Edges Routing
    ├── agents/
    │   ├── researcher.py     # Agent 1 (LLM + Tools)
    │   └── editor.py         # Agent 2 (LLM Synthesis)
    └── tools/
        └── search_tool.py    # Tavily Web Search and Simulated Tools
```

## 🚀 How to Run Locally

1. **Clone & Install:**
   ```bash
   git clone https://github.com/fmlucero/langgraph-swarm-orchestrator.git
   cd langgraph-swarm-orchestrator
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Configure Environment:**
   Create a `.env` file at the root:
   ```env
   # Model Keys
   HUGGINGFACE_API_KEY="your-hf-token"
   
   # Tool Keys
   TAVILY_API_KEY="your-tavily-token"  # Optional, falls back to mock search
   
   # Observability (LangSmith)
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY="your-langsmith-key"
   LANGCHAIN_PROJECT="Swarm-Orchestrator"
   ```

3. **Execute the Swarm:**
   Run the interactive CLI loop:
   ```bash
   python main.py
   ```
   *Ask the system a current event question to watch the Researcher invoke the search tool, pass the state backwards, and finally route to the Editor.*
