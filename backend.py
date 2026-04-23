from dotenv import load_dotenv
import os

from daytona import Daytona
from langchain_daytona import DaytonaSandbox

# Load .env file
load_dotenv()

def get_backend():
    # Get API key from environment
    api_key = os.getenv("DAYTONA_API_KEY")

    if not api_key:
        raise ValueError("DAYTONA_API_KEY not found in .env")

    # Set for SDK (important for this version)
    os.environ["DAYTONA_API_KEY"] = api_key

    # Create sandbox
    sandbox = Daytona().create()

    # Wrap it for LangChain/DeepAgents
    backend = DaytonaSandbox(sandbox=sandbox)

    return backend