import io
import unittest
from contextlib import redirect_stdout

from cursodeportes.logger import setup_logger


class TestLogger(unittest.TestCase):

    def setUp(self):
        self.output = self.enterContext(redirect_stdout(io.StringIO()))

    def test_two_loggers_keep_their_own_level(self):
        laptop = setup_logger("test_laptop", "DEBUG")
        server = setup_logger("test_server", "ERROR")
        laptop.debug("from laptop")
        server.debug("from server")
        self.assertIn("from laptop", self.output.getvalue())
        self.assertNotIn("from server", self.output.getvalue())

    def test_message_shows_its_date_and_level(self):
        setup_logger("test_format", "INFO").error("refused")
        self.assertRegex(
            self.output.getvalue(),
            r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \[ERROR\] refused$")