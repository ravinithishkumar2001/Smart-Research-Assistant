# 🔍 Smart Research Assistant with LangGraph

A production-ready AI research automation system built with LangGraph, featuring multi-agent orchestration, human-in-the-loop workflows, and persistent state management. This intelligent assistant conducts comprehensive research on any topic by coordinating specialized AI agents that search, analyze, and synthesize information into professional reports.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-0.2.16+-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.39+-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Demo Video](#demo-video)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technology Stack](#technology-stack)
- [API Keys Setup](#api-keys-setup)
- [Troubleshooting](#troubleshooting)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

---

## 🌟 Overview

The Smart Research Assistant leverages **LangGraph's stateful multi-agent architecture** to automate the research process. Instead of manually searching multiple sources, reading articles, and synthesizing information, users can simply enter a query and receive a comprehensive, well-structured research report with citations.

### What Makes This Special?

- **Multi-Agent Collaboration**: Four specialized AI agents work together autonomously
- **Human-in-the-Loop**: Manual approval checkpoints before critical decisions
- **State Persistence**: Checkpoint-based memory allows pausing and resuming research
- **Real-Time Monitoring**: Live progress tracking and status updates
- **Production-Ready**: Built-in error handling, validation, and recovery mechanisms

---

## ✨ Features

### Core Capabilities

✅ **Automated Web Research** - Searches multiple sources using Tavily API for current, relevant information  
✅ **Intelligent Analysis** - Extracts key themes, insights, and patterns from gathered data  
✅ **Professional Reports** - Generates structured reports with executive summaries and citations  
✅ **Human Oversight** - Pauses before final report generation for review and approval  
✅ **State Management** - Maintains conversation history and research progress across sessions  
✅ **Error Handling** - Graceful degradation with comprehensive error tracking  
✅ **Export Options** - Download reports in Markdown or plain text format  
✅ **Interactive UI** - Real-time progress bars, metrics, and tabbed interface  

### Advanced Features

- **Supervisor Agent Pattern**: Intelligent routing based on current workflow state
- **Checkpointing**: Resume interrupted research sessions using thread IDs
- **Streaming Responses**: Fast, responsive UI with incremental updates
- **Source Validation**: Quality assessment and reliability checks
- **Iteration Control**: Configurable max iterations to prevent infinite loops

---

## 🏗️ Architecture

### System Architecture

┌─────────────────────────────────────────────────────────────┐
│ User Query (Streamlit UI) │
└───────────────────────────┬─────────────────────────────────┘
│
▼
┌──────────────────┐
│ Supervisor │◄──────────┐
│ Agent │ │
│ (Coordinator) │ │
└────────┬─────────┘ │
│ │
┌──────────────┼──────────────┐ │
│ │ │ │
▼ ▼ ▼ │
┌──────────┐ ┌──────────┐ ┌──────────┐ │
│ Research │ │ Analysis │ │Summarize │ │
│ Agent │ │ Agent │ │ Agent │ │
│ (Tavily) │ │ (Groq) │ │ (Groq) │ │
└────┬─────┘ └────┬─────┘ └────┬─────┘ │
│ │ │ │
└──────────────┴──────────────┴─────────┘
│
▼
┌──────────────────┐
│ Human Approval │ (Checkpoint)
│ Required │
└─────────┬────────┘
│
▼
┌───────────────┐
│ Final Report │
│ Generated │
└───────────────┘

text

### Agent Workflow

1. **START** → User submits query
2. **Supervisor** → Evaluates state, decides next action
3. **Research** → Gathers web sources via Tavily
4. **Supervisor** → Routes to analysis
5. **Analysis** → Processes data, extracts insights
6. **Supervisor** → Routes to summarization
7. **⏸️ PAUSE** → Human approval checkpoint
8. **Summarization** → Creates final report
9. **END** → Report delivered to user

### State Management

The workflow uses a **TypedDict state schema** with these fields:

messages: Accumulated conversation history

query: Original user query

research_data: List of gathered sources

analysis_results: Processed insights

final_report: Generated report

next_action: Routing decision

iteration_count: Loop prevention

errors: Error tracking

status: Current workflow state

text

---

## 🎥 Demo Video

[Include your 5-10 minute demo video here]

**Demo Coverage:**
- Project introduction and architecture overview (1 min)
- Simple query demonstration (2 min)
- Complex query with human-in-the-loop (3 min)
- State persistence and checkpoint functionality (2 min)
- Code walkthrough and graph visualization (2 min)

---

## 🚀 Installation

### Prerequisites

- **Python 3.10 or higher**
- **pip** package manager
- **Git** (for cloning)
- **Groq API key** (free at https://console.groq.com/)
- **Tavily API key** (free at https://tavily.com/)

### Step-by-Step Setup

1. **Clone the repository**
git clone <your-repo-url>
cd langgraph-research-assistant

text

2. **Create virtual environment**
Windows
python -m venv venv
venv\Scripts\activate

Mac/Linux
python3 -m venv venv
source venv/bin/activate

text

3. **Install dependencies**
pip install -r requirements.txt

text

4. **Configure environment variables**
Create .env file
cp .env.example .env

Edit .env with your API keys
GROQ_API_KEY=gsk_your_key_here
TAVILY_API_KEY=tvly-your_key_here
text

5. **Verify installation**
python -c "from langchain_groq import ChatGroq; print('✅ Setup complete!')"

text

---

## ⚙️ Configuration

### Environment Variables (.env)

Required API Keys
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxx
TAVILY_API_KEY=tvly-xxxxxxxxxxxxxxxxxx

text

### Model Configuration (config.py)

Choose your Groq model (all free!)
MODEL_NAME = "llama-3.3-70b-versatile" # Recommended: Best reasoning

Alternatives:
"mixtral-8x7b-32768" # Large context window
"llama-3.1-70b-versatile" # Very reliable
"llama-3.1-8b-instant" # Ultra fast
Agent behavior
MAX_ITERATIONS = 10 # Prevent infinite loops
RESEARCH_DEPTH = 3 # Search depth
MAX_SEARCH_RESULTS = 5 # Sources per query
TEMPERATURE = 0.7 # LLM creativity (0-1)

text

---

## 📖 Usage

### Starting the Application

Ensure virtual environment is activated
streamlit run app.py

text

The app will open at `http://localhost:8501`

### Basic Workflow

1. **Enter Query**: Type your research question in the text input
2. **Start Research**: Click the "🚀 Start Research" button
3. **Monitor Progress**: Watch real-time updates as agents work
4. **Review Findings**: Examine research data and analysis in tabs
5. **Approve Report**: Click "✅ Approve & Generate Final Report"
6. **Download**: Export your report in Markdown or text format

### Example Queries

**Simple (Quick Test)**
Latest AI agent trends in 2025

text

**Intermediate (Your Domain)**
Multi-agent collaboration architectures using LangGraph

text

**Complex (Full Demo)**
LangGraph production deployment strategies and companies using it in 2025

text

**Domain-Specific**
Federated learning implementations for medical AI in 2025

text

### Advanced Features

**Session Persistence**
Each session has a unique thread_id
Change thread_id in sidebar to start a new session
Or keep the same thread_id to continue previous research
text

**Error Recovery**
If an error occurs, check the "⚠️ View Errors" expander
The system continues working and tracks all errors
Download debug information for troubleshooting
text

### Visualizing the Graph

Generate workflow diagram
python visualize_graph.py

Output: Mermaid diagram code
Copy to https://mermaid.live/ to visualize
text

---

## 📁 Project Structure

langgraph-research-assistant/
├── src/
│ ├── init.py
│ ├── agents/
│ │ ├── init.py
│ │ └── research_agents.py # Agent node implementations
│ ├── tools/
│ │ ├── init.py
│ │ └── search_tool.py # Tavily search integration
│ └── graph/
│ ├── init.py
│ ├── state.py # State schema definition
│ └── workflow.py # Graph builder and routing
├── .env # API keys (not in git)
├── .env.example # Template for API keys
├── .gitignore # Git ignore rules
├── app.py # Streamlit UI
├── config.py # Configuration settings
├── visualize_graph.py # Graph visualization tool
├── requirements.txt # Python dependencies
└── README.md # This file

text

### Key Files Explained

**app.py** - Streamlit frontend with progress tracking, tabs, and export functionality  
**config.py** - Central configuration for API keys, models, and agent settings  
**research_agents.py** - Implements all four agent nodes (supervisor, research, analysis, summarization)  
**workflow.py** - Builds the LangGraph StateGraph with routing logic and checkpointing  
**state.py** - Defines the TypedDict schema for workflow state  
**search_tool.py** - Tavily API integration for web search  

---

## 🛠️ Technology Stack

### Core Frameworks

| Technology | Version | Purpose |
|------------|---------|---------|
| **LangGraph** | 0.2.16+ | Multi-agent orchestration and state management |
| **LangChain** | 0.3.0+ | LLM integration and tooling |
| **Streamlit** | 1.39.0+ | Interactive web UI |
| **Python** | 3.10+ | Core programming language |

### AI & APIs

| Service | Purpose | Cost |
|---------|---------|------|
| **Groq** | LLM inference (Llama 3.3 70B) | Free tier |
| **Tavily** | Web search API | Free tier (1000 searches/month) |

### Key Libraries

- **langchain-groq**: Groq LLM integration
- **langchain-core**: Core abstractions and messages
- **langchain-community**: Community tools and integrations
- **tavily-python**: Tavily search client
- **python-dotenv**: Environment variable management

---

## 🔑 API Keys Setup

### Groq API Key (Free)

1. Visit https://console.groq.com/
2. Sign up / Log in
3. Navigate to "API Keys"
4. Click "Create API Key"
5. Name it (e.g., "LangGraph Demo")
6. Copy the key (starts with `gsk_`)
7. Paste into `.env` file

**Free Tier:**
- 14,400 requests per day
- 300,000 tokens per minute
- No credit card required

### Tavily API Key (Free)

1. Visit https://tavily.com/
2. Sign up / Log in
3. Navigate to https://app.tavily.com/home
4. Find "API Keys" section
5. Copy your API key (starts with `tvly-`)
6. Paste into `.env` file

**Free Tier:**
- 1,000 searches per month
- Advanced search depth included
- No credit card required

---

## 🐛 Troubleshooting

### Common Issues

**ModuleNotFoundError: No module named 'langchain_groq'**
Solution: Ensure virtual environment is activated and reinstall
venv\Scripts\activate
pip install langchain-groq

text

**API Key Not Found Error**
Solution: Check .env file exists and has correct format
No quotes needed around keys:
GROQ_API_KEY=gsk_your_actual_key_here

text

**Streamlit Won't Start**
Solution: Check if port 8501 is already in use
streamlit run app.py --server.port 8502

text

**Research Agent Timeout**
Solution: Check internet connection and Tavily API status
Increase timeout in search_tool.py if needed
text

**VS Code Not Finding Modules**
Solution: Select correct Python interpreter
Ctrl+Shift+P → "Python: Select Interpreter"
Choose the one from venv folder
text

### Error Recovery

The system includes built-in error handling:
- Errors are logged to state["errors"]
- Workflow continues even if individual agents fail
- Check "View Errors" expander in UI for details
- Download debug information for troubleshooting

---

## 🚀 Future Enhancements

### Planned Features

- [ ] **Multi-language Support**: Research in different languages
- [ ] **Citation Formatting**: APA, MLA, Chicago style options
- [ ] **Vector Store Integration**: Long-term memory with ChromaDB
- [ ] **Advanced Filtering**: Domain filtering, date ranges, source types
- [ ] **Report Templates**: Customizable report formats
- [ ] **Batch Processing**: Multiple queries in parallel
- [ ] **API Endpoint**: REST API for programmatic access
- [ ] **Authentication**: User accounts and saved research history
- [ ] **Export Formats**: PDF, DOCX, HTML export options
- [ ] **Graph Visualization**: Interactive workflow visualization in UI

### Potential Integrations

- **LangSmith**: Observability and debugging
- **PostgreSQL**: Production-grade persistence
- **Redis**: Distributed state management
- **FastAPI**: REST API wrapper
- **Docker**: Containerized deployment
- **Kubernetes**: Scalable cloud deployment

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Setup

Install dev dependencies
pip install -r requirements-dev.txt

Run tests
python -m pytest tests/

Format code
black src/ app.py

Lint
pylint src/ app.py

text

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **LangChain Team** - For LangGraph framework
- **Groq** - For fast, free LLM inference
- **Tavily** - For powerful web search API
- **Streamlit** - For easy-to-use web framework
- **Anthropic, Meta, Mistral** - For open model development

---

## 📞 Contact

**Project Maintainer**: [Your Name]  
**Email**: your.email@example.com  
**GitHub**: [@yourusername](https://github.com/yourusername)  
**LinkedIn**: [Your LinkedIn](https://linkedin.com/in/yourprofile)

---

## 📊 Project Stats

![GitHub Stars](https://img.shields.io/github/stars/yourusername/langgraph-research-assistant)
![GitHub Forks](https://img.shields.io/github/forks/yourusername/langgraph-research-assistant)
![GitHub Issues](https://img.shields.io/github/issues/yourusername/langgraph-research-assistant)

---

**Built with ❤️ using LangGraph | November 2025**

---

## 📚 Additional Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Groq Documentation](https://console.groq.com/docs)
- [Tavily Documentation](https://docs.tavily.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Academy](https://academy.langchain.com/)

---

*This project was created as a demonstration of LangGraph's capabilities for building production-ready, stateful AI agent systems with human-in-the-loop workflows and persistent state management.*#   S m a r t - R e s e a r c h - A s s i s t a n t  
 