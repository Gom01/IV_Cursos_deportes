import os
import unittest
from unittest.mock import patch

from kazoo.exceptions import NoNodeError
from kazoo.handlers.threading import KazooTimeoutError

from cursodeportes.configuration import Configuration


class TestConfiguration(unittest.TestCase):

    def setUp(self):
        self.enterContext(patch.dict(os.environ, {
            "LOG_LEVEL": "ERROR", "SERVER_ADDRESS": "localhost:2181"}))
        self.kazoo = self.enterContext(
            patch("cursodeportes.configuration.KazooClient"))
        self.client = self.kazoo.return_value

    def test_level_of_the_server_is_used_first(self):
        self.client.get.return_value = (b"DEBUG", None)
        self.assertEqual(Configuration().log_level(), "DEBUG")
        self.kazoo.assert_called_with(hosts="localhost:2181")

    def test_environment_is_used_if_the_server_does_not_respond(self):
        self.client.start.side_effect = KazooTimeoutError
        self.assertEqual(Configuration().log_level(), "ERROR")

    def test_environment_is_used_if_the_server_has_no_level(self):
        self.client.get.side_effect = NoNodeError
        self.assertEqual(Configuration().log_level(), "ERROR")

    def test_level_is_info_without_server_and_variable(self):
        os.environ.clear()
        self.assertEqual(Configuration().log_level(), "INFO")