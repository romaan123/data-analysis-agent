from daytona import Daytona
from langchain_daytona import DaytonaSandbox
import os

def get_backend():
    client = Daytona()
    sandbox_instance = client.create() 
    wrapper = DaytonaSandbox(sandbox=sandbox_instance)
    # We store the raw instance simply as 'raw'
    wrapper.raw = sandbox_instance
    return wrapper