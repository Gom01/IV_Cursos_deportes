import io
import unittest
from unittest.mock import patch

from cursodeportes.logger import setup_logger


@patch("sys.stdout", new_callable=io.StringIO)
class TestLogger(unittest.TestCase):

    def test_two_loggers_keep_their_own_level(self, stdout):
        laptop = setup_logger("test_laptop", "DEBUG")
        server = setup_logger("test_server", "ERROR")
        laptop.debug("from laptop")
        server.debug("from server")
        self.assertIn("from laptop", stdout.getvalue())
        self.assertNotIn("from server", stdout.getvalue())

    def test_message_shows_its_date_and_level(self, stdout):
        setup_logger("test_format", "INFO").error("refused")
        self.assertRegex(
            stdout.getvalue(),
            r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \[ERROR\] refused$")