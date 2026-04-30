🚀 Universal AI Data Analyst Agent
An autonomous pipeline that transforms raw CSV data into executive-level Slack reports using LLM reasoning and automated visualization.

🛠️ Tech Stack
Daytona: Standardized development environment management.

LangChain: Agentic orchestration and tool-calling framework.

LangSmith: Full-stack observability, tracing, and evaluation of AI runs.

Groq (Llama 3.1 8B): High-speed inference engine for data interpretation.

Slack SDK: Automated delivery of markdown reports and binary image uploads.

Pandas & Seaborn: Local statistical processing and dashboard generation.

⚙️ Architecture
Ingestion: Scans /data for CSV files and processes them locally to minimize token costs.

Visualization: Dynamically generates a PNG dashboard based on data types.

Reasoning: Passes statistical summaries to Llama 3.1 for insights and recommendations.

Delivery: Dispatches a multi-part message (Text + Image) to Slack via a custom LangChain tool.

Monitoring: Every step is traced in real-time via LangSmith for performance auditing.

🚀 Quick Start
1. Environment Setup
Create a .env file in the root directory:

Code snippet
# AI & Monitoring
GROQ_API_KEY=gsk_...
LANGSMITH_API_KEY=lsv2_pt_...
LANGSMITH_TRACING=true

# Communication
SLACK_BOT_TOKEN=xoxb-...
SLACK_CHANNEL_ID=C...

# Infrastructure
DAYTONA_API_KEY=dtn_...
2. Installation & Execution
Bash
pip install -r requirements.txt
python agent.py
📁 Project Structure
agent.py: Core logic for data discovery and AI reasoning.

slack_tool.py: Custom tool for Slack file and message handling.

data/: Directory for input CSVs and output dashboards.

.gitignore: Configured to protect .env and local datasets.