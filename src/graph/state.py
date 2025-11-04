from typing import Annotated, TypedDict, Literal
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class ResearchState(TypedDict):
    """State definition for research workflow with error tracking"""
    messages: Annotated[list[BaseMessage], add_messages]
    query: str
    research_data: list[dict]
    analysis_results: str
    final_report: str
    next_action: Literal["research", "analyze", "summarize", "end"]
    iteration_count: int
    errors: list[str]
    status: str
