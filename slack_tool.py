import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

@tool
def slack_send_report(text: str, file_path: str = None):
    """
    Sends a formatted markdown report and an optional dashboard image to Slack.
    """
    token = os.getenv("SLACK_BOT_TOKEN")
    channel_id = os.getenv("SLACK_CHANNEL_ID")
    client = WebClient(token=token)
    
    try:
        # 1. Send the emoji-rich text report
        print(f"📤 Sending text to {channel_id}...")
        client.chat_postMessage(
            channel=channel_id,
            text=text,
            mrkdwn=True
        )
        
        # 2. Upload the dashboard if it exists
        if file_path and os.path.exists(file_path):
            print(f"🖼️ Uploading dashboard: {file_path}")
            client.files_upload_v2(
                channel=channel_id,
                file=file_path,
                title="Data Analysis Dashboard",
                initial_comment="📊 Here is the visual breakdown of the data."
            )
        return "Report sent successfully."
    except SlackApiError as e:
        return f"Slack API Error: {e.response['error']}"