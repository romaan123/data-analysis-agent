import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from groq import Groq
from pathlib import Path
from dotenv import load_dotenv
from slack_tool import slack_send_report

# 1. FORCE LOAD ENVIRONMENT
# This looks for the .env file in the same folder as this script
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

# Initialize Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def run_analysis():
    print("🚀 Starting Universal Data Agent...")
    
    # --- DIAGNOSTIC CHECK ---
    token = os.getenv("SLACK_BOT_TOKEN")
    channel = os.getenv("SLACK_CHANNEL_ID")
    
    if not token or not token.startswith("xoxb-"):
        print(f"❌ ERROR: Invalid Token detected: {str(token)[:10]}...")
        print("Your token MUST start with 'xoxb-'. Check your .env file.")
        return
    
    print(f"✅ Environment Loaded. Target Channel: {channel}")
    # ------------------------

    # 2. DYNAMIC FILE DISCOVERY
    data_dir = "data/"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        
    csv_files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
    if not csv_files:
        print(f"❌ Error: No CSV files found in {data_dir}")
        return
    
    file_path = os.path.join(data_dir, csv_files[0])
    print(f"📂 Analyzing: {file_path}")
    
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()

    # 3. LOCAL DATA PROCESSING
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=['number']).columns.tolist()
    stats = df.describe(include='all').transpose().to_string()

    # 4. GENERATE VISUALS
    chart_path = os.path.join(data_dir, "dashboard.png")
    if numeric_cols and categorical_cols:
        print("📊 Drawing Charts...")
        plt.figure(figsize=(10, 6))
        sns.barplot(
            data=df.head(10), 
            x=categorical_cols[0], 
            y=numeric_cols[0], 
            hue=categorical_cols[0],
            palette="magma",
            legend=False
        )
        plt.title(f"Top 10: {numeric_cols[0]} by {categorical_cols[0]}")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(chart_path)
        plt.close() 
    else:
        chart_path = None

    # 5. AI EXECUTIVE SUMMARY
    print("🧠 Consulting AI for Insights...")
    prompt = f"""
    You are a Senior Business Analyst. Write a professional report for Slack.
    DATA: {csv_files[0]}
    STATS: {stats}
    
    INSTRUCTIONS:
    - Use Bold Headers and Emojis.
    - Include: Summary, Key Findings, and Recommendations.
    """

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    report_text = completion.choices[0].message.content

    # 6. DELIVERY
    print(f"📤 Attempting to send to Slack...")
    # We pass the token explicitly to the tool to be 100% sure
    result = slack_send_report.invoke({
        "text": report_text, 
        "file_path": chart_path
    })
    
    if "not_authed" in result:
        print(f"❌ Result: {result}")
        print("💡 TIP: Your token was likely revoked. Please rotate it in Slack and update .env.")
    else:
        print(f"🏁 Result: {result}")

if __name__ == "__main__":
    run_analysis()