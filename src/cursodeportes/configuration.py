import os


class Configuration:
    def log_level(self) -> str:
        return os.environ.get("LOG_LEVEL", "INFO")

    def server_address(self) -> str:
        return os.environ.get("SERVER_ADDRESS", "")