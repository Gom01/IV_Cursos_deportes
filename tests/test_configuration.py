import logging
import os
import unittest
from unittest.mock import patch

from kazoo.exceptions import NoNodeError
from kazoo.handlers.threading import KazooTimeoutError

from cursodeportes.configuration import Configuration


@patch("cursodeportes.configuration.KazooClient")
@patch.dict(os.environ, {"LOG_LEVEL": "ERROR",
                         "SERVER_ADDRESS": "localhost:2181"})
class TestConfiguration(unittest.TestCase):

    def setUp(self):
        self.logger = logging.getLogger("test_configuration")
        self.configuration = Configuration(self.logger)

    def test_level_of_the_server_is_used_first(self, kazoo):
        kazoo.return_value.get.return_value = (b"DEBUG", None)
        self.assertEqual(self.configuration.log_level(), "DEBUG")
        kazoo.assert_called_with(hosts="localhost:2181")
        kazoo.return_value.get.assert_called_with("/log_level")
        kazoo.return_value.stop.assert_called_once()

    def test_environment_is_used_if_the_server_does_not_respond(self, kazoo):
        kazoo.return_value.start.side_effect = KazooTimeoutError
        with self.assertLogs(self.logger, level="WARNING"):
            self.assertEqual(self.configuration.log_level(), "ERROR")

    def test_environment_is_used_if_the_server_has_no_level(self, kazoo):
        kazoo.return_value.get.side_effect = NoNodeError
        with self.assertLogs(self.logger, level="WARNING"):
            self.assertEqual(self.configuration.log_level(), "ERROR")

    @patch.dict(os.environ, clear=True)
    def test_level_is_info_without_server_and_variable(self, kazoo):
        self.assertEqual(self.configuration.log_level(), "INFO")
        kazoo.assert_not_called()