"""Checks for the frozen assets, preprocessing and Lambda handler.

Run from 09-serverless/ after `python download_assets.py`:

    uv run python -m unittest discover -s tests

The handler is called with a file:// URL for the local sample image, so the
tests do not need network access.
"""

from __future__ import annotations

import json
import unittest

import numpy as np

from download_assets import ASSETS, MANIFEST_PATH, MODULE_DIR, sha256_file
from lambda_function import (
    INPUT_NAME,
    OUTPUT_NAME,
    download_image,
    lambda_handler,
    prepare_image,
    session,
)

SAMPLE_PATH = MODULE_DIR / "sample.jpeg"
SAMPLE_URI = SAMPLE_PATH.as_uri()

# Graded answers and the tolerances the course accepts.
# None until the checksummed sample.jpeg has been run; those checks are skipped.
Q3_FIRST_PIXEL = None
Q3_TOLERANCE = 0.01
Q4_PROBABILITY = None
Q4_TOLERANCE = 0.02


class AssetTest(unittest.TestCase):
    def test_assets_match_manifest(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        for key, filename in ASSETS.items():
            with self.subTest(filename=filename):
                path = MODULE_DIR / filename
                self.assertTrue(path.is_file(), "run download_assets.py first")
                self.assertEqual(sha256_file(path), manifest[key]["sha256"])

    def test_graph_interface(self) -> None:
        (model_input,) = session.get_inputs()
        (model_output,) = session.get_outputs()

        self.assertEqual(INPUT_NAME, "input")
        self.assertEqual(OUTPUT_NAME, "output")
        self.assertEqual(model_input.shape[1:], [3, 200, 200])
        self.assertEqual(model_input.type, "tensor(float)")
        self.assertEqual(model_output.shape[1:], [1])


class PreprocessingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.image = download_image(SAMPLE_URI)
        cls.tensor = prepare_image(cls.image)

    def test_sample_is_1024_rgb(self) -> None:
        self.assertEqual(self.image.size, (1024, 1024))
        self.assertEqual(self.image.mode, "RGB")

    def test_tensor_shape_and_dtype(self) -> None:
        self.assertEqual(self.tensor.shape, (1, 3, 200, 200))
        self.assertEqual(self.tensor.dtype, np.float32)

    @unittest.skipIf(Q3_FIRST_PIXEL is None, "Q3 answer not recorded yet")
    def test_q3_first_pixel(self) -> None:
        self.assertAlmostEqual(
            float(self.tensor[0, 0, 0, 0]), Q3_FIRST_PIXEL, delta=Q3_TOLERANCE
        )


class HandlerTest(unittest.TestCase):
    def assert_response(self, response: dict) -> dict:
        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(response["headers"], {"Content-Type": "application/json"})
        body = json.loads(response["body"])
        self.assertEqual(set(body), {"straight_probability", "straight"})
        self.assertIsInstance(body["straight"], bool)
        self.assertEqual(body["straight"], body["straight_probability"] >= 0.5)
        return body

    def test_direct_event(self) -> None:
        body = self.assert_response(lambda_handler({"image_url": SAMPLE_URI}, None))

        if Q4_PROBABILITY is None:
            self.skipTest("Q4 answer not recorded yet")
        self.assertAlmostEqual(
            body["straight_probability"], Q4_PROBABILITY, delta=Q4_TOLERANCE
        )

    def test_api_gateway_event(self) -> None:
        direct = lambda_handler({"image_url": SAMPLE_URI}, None)
        event = {"body": json.dumps({"image_url": SAMPLE_URI})}

        body = self.assert_response(lambda_handler(event, None))

        self.assertEqual(body, json.loads(direct["body"]))


if __name__ == "__main__":
    unittest.main()
