import os
import unittest
from unittest.mock import patch

from cursodeportes.configuration import Configuration


class TestConfiguration(unittest.TestCase):

    def test_settings_come_from_the_environment(self):
        variables = {"LOG_LEVEL": "ERROR", "SERVER_ADDRESS": "localhost:8080"}
        with patch.dict(os.environ, variables):
            self.assertEqual(Configuration().log_level(), "ERROR")
            self.assertEqual(Configuration().server_address(),
                             "localhost:8080")

    def test_settings_have_default_values(self):
        with patch.dict(os.environ, clear=True):
            self.assertEqual(Configuration().log_level(), "INFO")
            self.assertEqual(Configuration().server_address(), "")