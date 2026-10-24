from __future__ import annotations

import importlib
import os
import sys
import unittest
from unittest import mock

API_MODULE = "lead_scoring.api"


def import_api_fresh():
    sys.modules.pop(API_MODULE, None)
    return importlib.import_module(API_MODULE)


class LegacyModelPathTest(unittest.TestCase):
    def test_model_path_is_rejected_with_a_clear_error(self) -> None:
        with mock.patch.dict(os.environ, {"MODEL_PATH": "/models/pipeline.bin"}):
            with self.assertRaisesRegex(RuntimeError, "ARTIFACTS_DIR"):
                import_api_fresh()

    def test_api_starts_without_model_path(self) -> None:
        with mock.patch.dict(os.environ):
            os.environ.pop("MODEL_PATH", None)
            api = import_api_fresh()

        self.assertEqual(api.health().status, "ok")


if __name__ == "__main__":
    unittest.main()
