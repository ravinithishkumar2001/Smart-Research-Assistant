from langchain_groq import ChatGroq  # ✅ Changed from ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from src.tools.search_tool import search_tool
from src.graph.state import ResearchState
from config import MODEL_NAME, TEMPERATURE, MAX_ITERATIONS, GROQ_API_KEY
import json

# Initialize Groq LLM (free and fast!)
llm = ChatGroq(
    model=MODEL_NAME,
    temperature=TEMPERATURE,
    api_key=GROQ_API_KEY,
    streaming=True,
    max_retries=2
)

def supervisor_node(state: ResearchState) -> dict:
    """Supervisor decides next action based on current state"""
    try:
        messages = state.get("messages", [])
        iteration = state.get("iteration_count", 0)
        research_data = state.get("research_data", [])
        analysis = state.get("analysis_results", "")
        
        # End conditions
        if iteration >= MAX_ITERATIONS:
            return {
                "next_action": "end",
                "status": "Max iterations reached"
            }
        
        # Simple decision logic
        if len(research_data) == 0:
            next_action = "research"
        elif len(research_data) > 0 and not analysis:
            next_action = "analyze"
        elif analysis and not state.get("final_report"):
            next_action = "summarize"
        else:
            next_action = "end"
        
        prompt = f"""You are a research supervisor. Based on the current state, decide the next action.

Current State:
- Query: {state.get('query', 'N/A')}
- Research items: {len(research_data)}
- Analysis complete: {bool(analysis)}
- Iteration: {iteration}/{MAX_ITERATIONS}

Available actions: research, analyze, summarize, end

Respond with ONLY ONE WORD: the next action."""
        
        response = llm.invoke([SystemMessage(content=prompt)] + messages[-3:])
        decided_action = response.content.strip().lower()
        
        # Validate action
        valid_actions = ["research", "analyze", "summarize", "end"]
        if decided_action not in valid_actions:
            decided_action = next_action  # Fallback to logic
        
        return {
            "next_action": decided_action,
            "iteration_count": iteration + 1,
            "status": f"Supervisor: routing to {decided_action}",
            "messages": [AIMessage(content=f"Routing to: {decided_action}")]
        }
        
    except Exception as e:
        return {
            "next_action": "end",
            "errors": state.get("errors", []) + [f"Supervisor error: {str(e)}"],
            "status": "Error in supervisor"
        }

def research_node(state: ResearchState) -> dict:
    """Research agent gathers information using Tavily search"""
    try:
        query = state.get("query", "")
        existing_data = state.get("research_data", [])
        
        if not query:
            return {
                "errors": state.get("errors", []) + ["No query provided for research"],
                "messages": [HumanMessage(content="⚠️ No query to research")]
            }
        
        # Perform search
        results = search_tool.invoke({"query": query})
        
        # Parse results
        if isinstance(results, str):
            try:
                results = json.loads(results)
            except:
                results = [{"content": results, "url": "N/A"}]
        
        if not isinstance(results, list):
            results = [results]
        
        # Add to existing data
        research_data = existing_data + results
        
        summary = f"🔍 Found {len(results)} new sources. Total: {len(research_data)}"
        
        return {
            "messages": [HumanMessage(content=summary)],
            "research_data": research_data,
            "status": "Research complete"
        }
        
    except Exception as e:
        error_msg = f"Research error: {str(e)}"
        return {
            "errors": state.get("errors", []) + [error_msg],
            "messages": [HumanMessage(content=f"⚠️ {error_msg}")],
            "status": "Research failed"
        }

def analysis_node(state: ResearchState) -> dict:
    """Analysis agent processes research data"""
    try:
        research_data = state.get("research_data", [])
        query = state.get("query", "")
        
        if not research_data:
            return {
                "errors": state.get("errors", []) + ["No data to analyze"],
                "messages": [HumanMessage(content="⚠️ No data available for analysis")],
                "analysis_results": "No data available",
                "status": "Analysis skipped"
            }
        
        # Prepare research summary
        research_summary = "\n\n".join([
            f"Source {i+1}: {item.get('content', item.get('answer', str(item)))[:500]}"
            for i, item in enumerate(research_data[:5])
        ])
        
        prompt = f"""Analyze these research findings for the query: "{query}"

Research Data:
{research_summary}

Provide a structured analysis with:
1. **Main Themes**: Key topics identified (3-5 bullet points)
2. **Key Findings**: Important facts and statistics (3-5 bullet points)
3. **Insights**: Notable trends or patterns (2-3 bullet points)
4. **Data Quality**: Assessment of source reliability

Keep it concise and actionable."""

        response = llm.invoke([SystemMessage(content=prompt)])
        
        return {
            "messages": [HumanMessage(content="🧠 Analysis complete")],
            "analysis_results": response.content,
            "status": "Analysis complete"
        }
        
    except Exception as e:
        error_msg = f"Analysis error: {str(e)}"
        return {
            "errors": state.get("errors", []) + [error_msg],
            "messages": [HumanMessage(content=f"⚠️ {error_msg}")],
            "status": "Analysis failed"
        }

def summarization_node(state: ResearchState) -> dict:
    """Create comprehensive final report"""
    try:
        query = state.get("query", "")
        research_data = state.get("research_data", [])
        analysis = state.get("analysis_results", "")
        
        if not analysis:
            return {
                "errors": state.get("errors", []) + ["No analysis available for report"],
                "messages": [HumanMessage(content="⚠️ Cannot create report without analysis")],
                "status": "Report generation failed"
            }
        
        # Extract sources
        sources = []
        for i, item in enumerate(research_data[:10], 1):
            url = item.get('url', 'N/A')
            title = item.get('title', f'Source {i}')
            sources.append(f"{i}. [{title}]({url})")
        
        sources_text = "\n".join(sources) if sources else "No sources available"
        
        prompt = f"""Create a comprehensive research report on: "{query}"

Analysis Results:
{analysis}

Number of Sources: {len(research_data)}

Format the report professionally:

# Research Report: {query}

## Executive Summary
Provide a 2-3 sentence overview of key findings.

## Key Findings
Present main discoveries in bullet points (5-7 points).

## Detailed Analysis
Elaborate on the findings with supporting details (2-3 paragraphs).

## Recommendations
Based on the research, provide 3-5 actionable recommendations.

## Methodology
- Sources analyzed: {len(research_data)}
- Research depth: Advanced web search
- Analysis framework: Multi-agent coordination

## Sources
{sources_text}

Make it professional, well-structured, and actionable."""

        response = llm.invoke([SystemMessage(content=prompt)])
        
        return {
            "final_report": response.content,
            "messages": [HumanMessage(content="📝 Final report generated")],
            "next_action": "end",
            "status": "Report complete"
        }
        
    except Exception as e:
        error_msg = f"Report generation error: {str(e)}"
        return {
            "errors": state.get("errors", []) + [error_msg],
            "messages": [HumanMessage(content=f"⚠️ {error_msg}")],
            "status": "Report generation failed"
        }
