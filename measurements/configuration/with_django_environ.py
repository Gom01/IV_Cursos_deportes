from environ import Env

env = Env()
env.read_env(".env")

level = env.str("LOG_LEVEL", "INFO")
print(f"LOG_LEVEL: {level}")
address = env.str("SERVER_ADDRESS", "")
print(f"SERVER_ADDRESS: {address}")