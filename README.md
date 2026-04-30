# 🚀 Universal AI Data Analyst Agent
An autonomous data pipeline that transforms raw CSV datasets into executive-level Slack reports using LLM reasoning and automated visualization.

# 🛠️ Tech Stack
Daytona: Standardized development environment and workspace management.

LangChain: Agentic orchestration and tool-calling framework.

LangSmith: Full-stack observability, tracing, and performance evaluation.

Groq (Llama 3.1 8B): Ultra-high-speed inference engine for data interpretation.

Slack SDK: Automated delivery of markdown reports and multi-part file uploads.

Pandas & Seaborn: Local statistical processing and dynamic dashboard generation.

# ⚙️ Architecture
Ingestion: Automatically scans the /data directory for CSV files and processes them locally to minimize token costs.

Visualization: Dynamically generates high-resolution Seaborn dashboards based on detected data types.

Reasoning: Passes statistical summaries to Llama 3.1 via Groq for deep insights and strategic recommendations.

Delivery: Dispatches a structured report (Text + Image) to a designated Slack channel via custom LangChain tools.

Monitoring: Every execution step is traced in real-time via LangSmith for auditing and debugging.

# 🚀 Quick Start
1. Environment Setup
Create a .env file in the root directory and populate it with your credentials:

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
# Install dependencies
pip install -r requirements.txt

# Run the agent
python agent.py

# 📁 Project Structure
agent.py: Core logic for data discovery, AI reasoning, and orchestration.

slack_tool.py: Specialized LangChain tool for handling Slack API interactions.

data/: Local directory for input CSVs and generated visualization outputs.

.gitignore: Pre-configured to protect sensitive .env files and local datasets.
