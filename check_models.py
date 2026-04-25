import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()  # Loads your GOOGLE_API_KEY from .env

# Configure the library with your API Key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# List available models
print("Available Gemini Models:")
print("-" * 30)

for m in genai.list_models():
    # We filter for 'generateContent' to see which ones you can actually chat with
    if 'generateContent' in m.supported_generation_methods:
        print(f"Model ID: {m.name}")