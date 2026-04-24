import os
from dotenv import load_dotenv
from backend import get_backend
from slack_tool import slack_send_message
from deepagents import create_deep_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.utils.uuid import uuid7
from langchain_groq import ChatGroq

load_dotenv()

# 1. Setup Backend
backend = get_backend()
raw = backend._sandbox 

# 2. Upload Data
print("Uploading data...")
try:
    with open("data/sales_data.csv", "rb") as f:
        raw.fs.upload_file(f.read(), "/home/daytona/data/sales_data.csv")
    print("Upload successful!")
except Exception as e:
    print(f"Upload failed: {e}")

# 3. TOOLS (Keep docstrings short to save tokens)
def write_to_file(file_path: str, content: str) -> str:
    """Write text to a file path."""
    raw.fs.upload_file(content.encode(), file_path)
    return f"Wrote {file_path}"

def execute_command(command: str) -> str:
    """Run a shell command."""
    result = raw.process.exec(command)
    return f"Out: {result.stdout}"

# 4. Initialize Groq 8B
llm = ChatGroq(
    model="llama-3.1-8b-instant", 
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

# Use only essential tools to reduce token overhead
all_tools = [write_to_file, execute_command]

agent = create_deep_agent(
    model=llm, 
    tools=all_tools,
    backend=backend,
    checkpointer=InMemorySaver(),
)

# 5. CONCISE TASK (Short prompts = fewer tokens)
# Change the thread_id to something new to clear memory
config = {"configurable": {"thread_id": "fresh-start-001"}}
input_message = {
    "role": "user",
    "content": "Chart 'Total Revenue' vs 'Item Type' from '/home/daytona/data/sales_data.csv'. Save to '/home/daytona/data/revenue_chart.png' and upload to Slack."
}

print("Agent is starting (Low-Token Mode)...")
try:
    for step in agent.stream({"messages": [input_message]}, config, stream_mode="values"):
        if "messages" in step and step["messages"]:
            step["messages"][-1].pretty_print()
except Exception as e:
    # If TPM still hits, we wait 10 seconds and try one last time
    print(f"\nExecution snag: {e}")