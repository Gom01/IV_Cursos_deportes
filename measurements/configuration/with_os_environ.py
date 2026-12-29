import os


level = os.environ.get("LOG_LEVEL", "INFO")
print(f"LOG_LEVEL: {level}")
address = os.environ.get("SERVER_ADDRESS", "")
print(f"SERVER_ADDRESS: {address}")
