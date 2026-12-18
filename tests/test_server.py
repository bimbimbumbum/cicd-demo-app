import os
import sys
import unittest
from unittest.mock import MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from server import Handler  # noqa: E402


class TestHandler(unittest.TestCase):
    def make_handler(self, path):
        handler = Handler.__new__(Handler)
        handler.path = path
        handler.wfile = MagicMock()
        handler.send_response = MagicMock()
        handler.send_header = MagicMock()
        handler.end_headers = MagicMock()
        return handler

    def test_health(self):
        h = self.make_handler("/health")
        h.do_GET()
        h.send_response.assert_called_with(200)

    def test_add_valid(self):
        h = self.make_handler("/add?a=2&b=3")
        h.do_GET()
        h.send_response.assert_called_with(200)

    def test_add_invalid(self):
        h = self.make_handler("/add?a=x&b=3")
        h.do_GET()
        h.send_response.assert_called_with(400)
