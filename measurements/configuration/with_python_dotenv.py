import os
from dotenv import load_dotenv

load_dotenv()
level = os.getenv("LOG_LEVEL", "INFO")
print(f"LOG_LEVEL: {level}")
address = os.getenv("SERVER_ADDRESS", "")
print(f"SERVER_ADDRESS: {address}")