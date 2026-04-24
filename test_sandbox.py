from dotenv import load_dotenv
import os

from daytona import Daytona
from langchain_daytona import DaytonaSandbox

load_dotenv()

# IMPORTANT: set env var (this is what SDK expects)
os.environ["DAYTONA_API_KEY"] = os.getenv("DAYTONA_API_KEY")

sandbox = Daytona().create()
backend = DaytonaSandbox(sandbox=sandbox)

result = backend.execute("echo ready")
print(result)