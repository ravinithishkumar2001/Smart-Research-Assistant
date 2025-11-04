# Smart Research Assistant with LangGraph

A production-ready multi-agent research assistant powered by LangGraph, featuring human-in-the-loop workflows, persistent state management, and intelligent agent orchestration.

## Features

- **Multi-Agent System**: Coordinated supervisor, research, analysis, and summarization agents
- **Human-in-the-Loop**: Manual approval before final report generation
- **Persistent State**: Checkpoint-based memory with thread management
- **Error Handling**: Comprehensive error tracking and graceful degradation
- **Streaming UI**: Real-time progress updates and status tracking
- **Interactive Interface**: Built with Streamlit for intuitive user experience

## Architecture
User Query → Supervisor Agent
├→ Research Agent (Tavily API)
├→ Analysis Agent (Claude 3.5)
└→ Summarization Agent (with approval)
└→ Final Report


## Quick Start

### Prerequisites

- Python 3.10+
- Anthropic API key
- Tavily API key

### Installation

1. Clone and navigate to the project:

cd langgraph-research-assistant

2. Create virtual environment:

python -m venv venv
venv\Scripts\activate # Windows

source venv/bin/activate # Mac/Linux


3. Install dependencies:

pip install -r requirements.txt


4. Configure environment variables:
Create `.env` file:

ANTHROPIC_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here


### Run the Application

streamlit run app.py


Access at: http://localhost:8501

## 📊 Visualization

Generate workflow diagram:

python visualize_graph.py


## 🎯 Usage

1. Enter your research query in the text input
2. Click "Start Research"
3. Monitor agent progress in real-time
4. Review research findings and analysis
5. Approve and generate final report
6. Download report in Markdown or text format

### Example Queries

- "Latest developments in AI agent frameworks 2025"
- "Compare federated learning approaches for healthcare"
- "Multi-agent system architectures best practices"

## 📁 Project Structure


langgraph-research-assistant/
├── src/
│ ├── agents/ # Agent implementations
│ ├── tools/ # Search and utility tools
│ └── graph/ # Workflow and state definitions
├── app.py # Streamlit UI
├── config.py # Configuration management
├── visualize_graph.py # Graph visualization
└── requirements.txt # Dependencies


## 🔧 Configuration

Edit `config.py` to modify:
- Model selection (default: Claude 3.5 Sonnet)
- Temperature settings
- Max iterations
- Search depth and result limits

## 🐛 Troubleshooting

**ModuleNotFoundError**: Ensure virtual environment is activated
**API Key Errors**: Verify keys in .env file
**Import Errors**: Reinstall dependencies with `pip install -r requirements.txt`

## 📝 License

MIT License

## 👨‍💻 Author

Built with LangGraph by Nithish kumar Ravi

🚀 Run Your App

# Activate virtual environment
venv\Scripts\activate

# Run the app
streamlit run app.py

# In another terminal, generate visualization
python visualize_graph.py

