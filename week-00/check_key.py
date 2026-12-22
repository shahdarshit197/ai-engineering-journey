import os

from dotenv import load_dotenv

load_dotenv()  # reads .env and loads the key into environment variables
key = os.getenv("ANTHROPIC_API_KEY")
print("Key loaded:", key is not None, "| length:", len(key) if key else 0)