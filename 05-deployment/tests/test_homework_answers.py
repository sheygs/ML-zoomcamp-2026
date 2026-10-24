from __future__ import annotations

import unittest

from homework.leads import Q3_LEAD, Q4_LEAD
from lead_scoring.artifacts import (
    DEFAULTS_PATH,
    METADATA_PATH,
    PIPELINE_PATH,
    read_json,
    sha256_file,
)
from lead_scoring.scorer import LeadScorer

GRADED_PIPELINE_SHA256 = (
    "1646bbdcd38d4f044da6b630c5b332c93a314245a8c21929011c42de51f629f1"
)
# The assignment accepts answers within this absolute tolerance.
TOLERANCE = 0.005


class ArtifactTest(unittest.TestCase):
    def test_pipeline_is_the_graded_artifact(self) -> None:
        self.assertEqual(sha256_file(PIPELINE_PATH), GRADED_PIPELINE_SHA256)

    def test_metadata_checksums_match_artifacts(self) -> None:
        metadata = read_json(METADATA_PATH)

        self.assertEqual(metadata["model_sha256"], sha256_file(PIPELINE_PATH))
        self.assertEqual(
            metadata["feature_defaults_sha256"], sha256_file(DEFAULTS_PATH)
        )


class AnswerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.scorer = LeadScorer.from_artifacts()

    def test_q3_probability(self) -> None:
        probability = self.scorer.predict_probability(Q3_LEAD)

        self.assertAlmostEqual(probability, 0.533, delta=TOLERANCE)

    def test_q4_probability(self) -> None:
        probability = self.scorer.predict_probability(Q4_LEAD)

        self.assertAlmostEqual(probability, 0.770, delta=TOLERANCE)

    def test_prediction_is_deterministic(self) -> None:
        self.assertEqual(self.scorer.predict(Q4_LEAD), self.scorer.predict(Q4_LEAD))


if __name__ == "__main__":
    unittest.main()
