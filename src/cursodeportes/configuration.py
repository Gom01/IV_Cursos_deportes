import os
import logging

from kazoo.client import KazooClient
from kazoo.exceptions import NoNodeError
from kazoo.handlers.threading import KazooTimeoutError


class Configuration:
    def __init__(self, logger: logging.Logger):
        self._logger = logger

    def log_level(self) -> str:
        server_level = self._level_from_server()
        if server_level:
            return server_level
        return os.environ.get("LOG_LEVEL", "INFO")

    def server_address(self) -> str:
        return os.environ.get("SERVER_ADDRESS", "")

    def _level_from_server(self) -> str | None:
        address = self.server_address()
        if not address:
            return None

        client = KazooClient(hosts=address)
        try:
            client.start(timeout=2)
            value, stat = client.get("/log_level")
            return value.decode()
        except (KazooTimeoutError, NoNodeError) as error:
            self._logger.warning("Could not retrieve log level " \
            "from server: %r", error)
            return None
        finally:
            client.stop()