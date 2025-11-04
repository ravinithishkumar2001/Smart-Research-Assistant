import streamlit as st
from langchain_core.messages import HumanMessage
from src.graph.workflow import build_graph
import time
import traceback

st.set_page_config(
    page_title="Research Assistant",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .stButton>button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🔍 Smart Research Assistant</h1>', unsafe_allow_html=True)
st.markdown("**Powered by LangGraph Multi-Agent System with Groq**")
st.divider()

# Initialize session state
if "graph" not in st.session_state:
    with st.spinner("Initializing AI agents..."):
        try:
            st.session_state.graph = build_graph()
            st.session_state.thread_id = f"research-{int(time.time())}"
            st.session_state.research_history = []
        except Exception as e:
            st.error(f"Failed to initialize: {str(e)}")
            st.stop()

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    thread_id = st.text_input(
        "Thread ID",
        value=st.session_state.thread_id,
        help="Unique identifier for this research session"
    )
    st.session_state.thread_id = thread_id
    
    st.divider()
    
    st.subheader("📊 Session Stats")
    if "last_result" in st.session_state:
        result = st.session_state.last_result
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Sources", len(result.get('research_data', [])))
            st.metric("Iterations", result.get('iteration_count', 0))
        with col2:
            errors = len(result.get('errors', []))
            st.metric("Errors", errors, delta=None if errors == 0 else "⚠️")
            st.metric("Status", "✅" if result.get('final_report') else "⏳")
    
    st.divider()
    
    if st.button("🔄 Reset Session", type="secondary"):
        for key in list(st.session_state.keys()):
            if key != 'graph':
                del st.session_state[key]
        st.session_state.thread_id = f"research-{int(time.time())}"
        st.rerun()
    
    st.divider()
    st.caption("💡 Tip: The system pauses before generating the final report for your approval.")

# Main interface
col1, col2 = st.columns([3, 1])

with col1:
    query = st.text_input(
        "🎯 Enter your research query:",
        placeholder="e.g., Latest AI agent trends in 2025",
        label_visibility="visible"
    )

with col2:
    st.write("")  # Spacing
    start_button = st.button("🚀 Start Research", type="primary", use_container_width=True)

# Example queries
with st.expander("💡 Example Queries"):
    st.markdown("""
    - Latest AI agent trends in 2025
    - LangGraph production deployment strategies
    - Multi-agent collaboration architectures
    - Federated learning for medical AI implementations
    """)

# Main research flow
if start_button:
    if not query:
        st.error("⚠️ Please enter a research query")
    else:
        st.session_state.current_query = query
        
        progress_container = st.container()
        
        with progress_container:
            st.subheader("🤖 Agents Working...")
            progress_bar = st.progress(0)
            status_text = st.empty()
            messages_box = st.empty()
            
            try:
                config = {"configurable": {"thread_id": st.session_state.thread_id}}
                
                initial_state = {
                    "messages": [HumanMessage(content=query)],
                    "query": query,
                    "research_data": [],
                    "analysis_results": "",
                    "final_report": "",
                    "next_action": "research",
                    "iteration_count": 0,
                    "errors": [],
                    "status": "Starting..."
                }
                
                # Simulate progress with status updates
                for i in range(30):
                    progress_bar.progress(i + 1)
                    status_text.text("🔍 Initializing research agents...")
                    time.sleep(0.02)
                
                # Run until interrupt (before summarize)
                result = st.session_state.graph.invoke(initial_state, config)
                
                for i in range(30, 70):
                    progress_bar.progress(i + 1)
                    status_text.text(f"📊 {result.get('status', 'Processing...')}")
                    time.sleep(0.02)
                
                # Display messages
                messages = result.get("messages", [])
                if messages:
                    msg_text = "\n".join([f"• {m.content}" for m in messages[-5:]])
                    messages_box.info(msg_text)
                
                for i in range(70, 100):
                    progress_bar.progress(i + 1)
                    time.sleep(0.02)
                
                st.session_state.last_result = result
                progress_bar.progress(100)
                status_text.text("✅ Research phase complete!")
                
                time.sleep(0.5)
                st.success("✨ Research complete! Review the findings below.")
                
            except Exception as e:
                st.error(f"❌ Error during research: {str(e)}")
                with st.expander("🐛 Debug Information"):
                    st.code(traceback.format_exc())

# Display results
if "last_result" in st.session_state and "current_query" in st.session_state:
    result = st.session_state.last_result
    
    st.divider()
    st.subheader("📋 Research Results")
    
    # Create tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "🔍 Research Data", "🧠 Analysis", "📝 Final Report"])
    
    with tab1:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📚 Sources Found", len(result.get('research_data', [])))
        with col2:
            st.metric("🔄 Iterations", result.get('iteration_count', 0))
        with col3:
            errors = result.get('errors', [])
            st.metric("⚠️ Errors", len(errors))
        
        st.write(f"**Query:** {st.session_state.current_query}")
        st.write(f"**Status:** {result.get('status', 'Unknown')}")
        
        if errors:
            with st.expander("⚠️ View Errors"):
                for i, error in enumerate(errors, 1):
                    st.warning(f"{i}. {error}")
    
    with tab2:
        research_data = result.get("research_data", [])
        st.write(f"**Total sources gathered:** {len(research_data)}")
        
        if research_data:
            for i, item in enumerate(research_data[:10], 1):
                with st.expander(f"Source {i}: {item.get('title', item.get('url', 'Unknown'))[:100]}"):
                    st.write("**Content:**")
                    content = item.get('content', item.get('answer', str(item)))
                    st.write(content[:1000] + "..." if len(content) > 1000 else content)
                    if 'url' in item:
                        st.write(f"**URL:** {item['url']}")
        else:
            st.info("No research data available yet.")
    
    with tab3:
        analysis = result.get("analysis_results", "")
        if analysis:
            st.markdown(analysis)
        else:
            st.info("Analysis not yet performed. Run research first.")
    
    with tab4:
        final_report = result.get("final_report", "")
        
        if final_report:
            st.markdown(final_report)
            
            col1, col2 = st.columns(2)
            with col1:
                st.download_button(
                    "📥 Download Report (Markdown)",
                    final_report,
                    file_name=f"research_report_{int(time.time())}.md",
                    mime="text/markdown"
                )
            with col2:
                st.download_button(
                    "📄 Download Report (Text)",
                    final_report,
                    file_name=f"research_report_{int(time.time())}.txt",
                    mime="text/plain"
                )
        else:
            st.info("📝 Final report not yet generated.")
            
            if result.get("analysis_results"):
                st.write("**Ready to generate final report!**")
                
                if st.button("✅ Approve & Generate Final Report", type="primary"):
                    with st.spinner("📝 Generating final report..."):
                        try:
                            config = {"configurable": {"thread_id": st.session_state.thread_id}}
                            # Continue from checkpoint
                            final_result = st.session_state.graph.invoke(None, config)
                            st.session_state.last_result = final_result
                            st.success("✅ Final report generated!")
                            time.sleep(1)
                            st.rerun()
                        except Exception as e:
                            st.error(f"Error generating report: {str(e)}")

# Footer
st.divider()
st.caption("🤖 Powered by LangGraph • Built with Streamlit • Uses Groq (Llama 3.3 70B) & Tavily Search")
