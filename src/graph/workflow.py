from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from src.graph.state import ResearchState
from src.agents.research_agents import (
    supervisor_node,
    research_node,
    analysis_node,
    summarization_node
)

def route_next(state: ResearchState) -> str:
    """Route to next node based on supervisor decision"""
    action = state.get("next_action", "end")
    
    route_map = {
        "research": "research",
        "analyze": "analyze",
        "summarize": "summarize"
    }
    
    return route_map.get(action, "end")

def build_graph():
    """Build the research workflow graph with checkpointing and error handling"""
    
    # Create graph builder
    builder = StateGraph(ResearchState)
    
    # Add nodes
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("research", research_node)
    builder.add_node("analyze", analysis_node)
    builder.add_node("summarize", summarization_node)
    
    # Add edges
    builder.add_edge(START, "supervisor")
    
    # Conditional routing from supervisor
    builder.add_conditional_edges(
        "supervisor",
        route_next,
        {
            "research": "research",
            "analyze": "analyze",
            "summarize": "summarize",
            "end": END
        }
    )
    
    # All agents return to supervisor
    builder.add_edge("research", "supervisor")
    builder.add_edge("analyze", "supervisor")
    builder.add_edge("summarize", END)
    
    # Compile with memory and human-in-the-loop
    memory = MemorySaver()
    graph = builder.compile(
        checkpointer=memory,
        interrupt_before=["summarize"]  # Pause before final report
    )
    
    return graph
