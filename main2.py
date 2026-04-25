import os
import pandas as pd
from dotenv import load_dotenv
from groq import Groq
from slack_tool import slack_send_message

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def run_analysis():
    # 1. PRE-PROCESS (Local Python Execution)
    # We do the heavy lifting here so we don't send a massive file to the AI
    print("Step 1: Reading and processing sales_data.csv...")
    try:
        df = pd.read_csv("data/sales_data.csv")
        # Clean column names to prevent KeyError
        df.columns = df.columns.str.strip()
        
        # Calculate summary
        summary = df.groupby('Item Type')['Total Revenue'].sum().sort_values(ascending=False).reset_index()
        
        # Convert to a small string for the AI
        summary_text = summary.to_string(index=False)
        print("✅ Data processed locally.")
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return

    # 2. DEFINE THE TASK
    # We keep the prompt short and surgical
    task_prompt = f"""
    Below is a summary of sales revenue:
    {summary_text}

    Task: Write a professional Slack message including:
    - A brief header.
    - A clean table of the data.
    - The total revenue calculated from these items.
    
    Return ONLY the final message.
    """

    # 3. CALL THE AI (Groq - Llama 3.1 8B)
    print("Step 2: Asking AI to format the message...")
    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": task_prompt}],
            temperature=0,
        )
        slack_text = completion.choices[0].message.content
        print("\n--- AI PREVIEW ---")
        print(slack_text)
        print("------------------\n")
    except Exception as e:
        print(f"❌ Error calling Groq: {e}")
        return

    # 4. SEND TO SLACK
    print("Step 3: Sending to Slack...")
    try:
        # CRITICAL FIX: The tool expects "text", not "message"
        slack_send_message.invoke({"text": slack_text})
        print("✅ Success! Check your Slack channel.")
    except Exception as e:
        print(f"❌ Slack Error: {e}")

if __name__ == "__main__":
    run_analysis()