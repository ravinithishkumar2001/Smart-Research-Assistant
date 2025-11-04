from src.agents.research_agents import supervisor_node, research_node
from src.graph.state import ResearchState
from langchain_core.messages import HumanMessage

# Test supervisor
test_state = {
    "messages": [HumanMessage(content="test query")],
    "query": "test query",
    "research_data": [],
    "analysis_results": "",
    "final_report": "",
    "next_action": "",
    "iteration_count": 0
}

result = supervisor_node(test_state)
print("Supervisor decision:", result.get("next_action"))

# Test research
result = research_node(test_state)
print("Research results:", len(result.get("research_data", [])))
