from __future__ import annotations

import importlib
import os
import unittest
from unittest import mock

import homework.client


class BaseUrlTest(unittest.TestCase):
    def test_trailing_slash_is_removed(self) -> None:
        self.addCleanup(importlib.reload, homework.client)
        with mock.patch.dict(os.environ, {"API_URL": "http://localhost:9696/"}):
            client = importlib.reload(homework.client)

        self.assertEqual(client.BASE_URL, "http://localhost:9696")


if __name__ == "__main__":
    unittest.main()
