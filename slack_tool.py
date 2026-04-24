import os
from langchain.tools import tool
from slack_sdk import WebClient
from backend import get_backend

@tool
def slack_send_message(text: str, file_path: str = None) -> str:
    """
    Sends a message and an optional file to Slack.
    - text: The message content to send.
    - file_path: The absolute path to the file in the Daytona sandbox (e.g., '/home/daytona/data/chart.png').
    """
    # 1. Setup Slack Client
    token = os.getenv("SLACK_USER_TOKEN")
    if not token:
        return "Error: SLACK_USER_TOKEN not found in environment variables."
        
    client = WebClient(token=token)
    channel_id = "C0AV6AXV344" 
    
    # 2. Setup Backend Access
    try:
        backend = get_backend()
        # Using the internal sandbox instance discovered in previous logs
        # We also check for the wrapper's own read method as a backup
        raw_sandbox = backend._sandbox 
    except Exception as e:
        return f"Error connecting to backend: {str(e)}"
    
    try:
        if not file_path:
            # Case A: Simple Text Message
            client.chat_postMessage(channel=channel_id, text=text)
            return "Text message sent successfully to Slack."
        else:
            # Case B: Message with File Upload
            print(f"Attempting to download {file_path} from sandbox...")
            
            file_content = None
            
            # --- Robust Download Logic ---
            # Attempt 1: Top-level download_file (Raw SDK)
            if hasattr(raw_sandbox, "download_file"):
                file_content = raw_sandbox.download_file(file_path)
            # Attempt 2: download_file_content (Common in some SDK versions)
            elif hasattr(raw_sandbox, "download_file_content"):
                file_content = raw_sandbox.download_file_content(file_path)
            # Attempt 3: Use the LangChain Wrapper's method if it exists
            elif hasattr(backend, "read_file"):
                file_content = backend.read_file(file_path)
            
            if file_content is None:
                return f"Error: Could not find a valid download method for {file_path}."

            # If the response is an object (like FileDownloadResponse), extract bytes
            if hasattr(file_content, "content"):
                file_content = file_content.content

            print(f"Uploading to Slack channel {channel_id}...")
            client.files_upload_v2(
                channel=channel_id,
                content=file_content, 
                initial_comment=text,
                filename="revenue_chart.png"
            )
            return "File and message sent successfully to Slack."
            
    except Exception as e:
        return f"Error in slack_send_message tool: {str(e)}"