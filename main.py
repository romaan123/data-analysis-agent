import os
from dotenv import load_dotenv
from backend import get_backend
from slack_tool import slack_send_message
from deepagents import create_deep_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.utils.uuid import uuid7
import pandas as pd

# Use the 2026-standard LangChain Google connector
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# 1. Setup Backend & Data
backend = get_backend()
raw = backend._sandbox 

print("Uploading data...")
with open("data/sales_data.csv", "rb") as f:
    raw.fs.upload_file(f.read(), "/home/daytona/data/sales_data.csv")
print("Upload successful!")

# 2. Tools
def write_to_file(file_path: str, content: str) -> str:
    """Writes text content to a specific file path in the sandbox."""
    raw.fs.upload_file(content.encode(), file_path)
    return f"Successfully wrote to {file_path}"

def execute_command(command: str) -> str:
    """Executes a shell command in the sandbox and returns output."""
    result = raw.process.exec(command)
    return f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}"

def get_sales_summary() -> str:
    """
    Reads the sales data from the sandbox and returns a 
    concise text summary of Total Revenue per Item Type.
    """
    # 1. Access the data (Daytona sandbox path)
    file_path = "/home/daytona/data/sales_data.csv"
    
    # 2. Process locally with Pandas (0 tokens used!)
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip() # Clean column names
    
    summary = df.groupby('Item Type')['Total Revenue'].sum().sort_values(ascending=False).reset_index()
    
    # 3. Return a tiny string that fits in the LLM's 'brain'
    return summary.to_string(index=False)

# 3. Initialize Gemini 2.0 (The 2026 Fix)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite", 
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)

all_tools = [get_sales_summary, slack_send_message]

agent = create_deep_agent(
    model=llm, 
    tools=all_tools,
    backend=backend,
    checkpointer=InMemorySaver(),
)

# 4. Run Task
config = {"configurable": {"thread_id": str(uuid7())}}
input_message = {
    "role": "user",
    "content": (
        "1. Use the 'get_sales_summary' tool to get the revenue data.\n"
        "2. Format that data into a clean table.\n"
        "3. Send that final table to Slack using 'slack_send_message'."
    )
}

print("Agent is starting with Gemini 2.0 Flash...")
try:
    for step in agent.stream({"messages": [input_message]}, config, stream_mode="values"):
        if "messages" in step and step["messages"]:
            step["messages"][-1].pretty_print()
except Exception as e:
    print(f"\nExecution snag: {e}")