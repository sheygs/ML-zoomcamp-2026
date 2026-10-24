from __future__ import annotations

import unittest

from lead_scoring.features import normalize_record

DEFAULTS = {
    "number_of_courses_viewed": 2.0,
    "annual_income": 55051.0,
    "interaction_count": 4.0,
    "lead_score": 0.49,
}


class NormalizeRecordTest(unittest.TestCase):
    def test_missing_categoricals_become_na(self) -> None:
        record = normalize_record({"lead_source": ""}, DEFAULTS)

        self.assertEqual(record["lead_source"], "NA")
        self.assertEqual(record["industry"], "NA")

    def test_missing_numericals_use_training_medians(self) -> None:
        record = normalize_record({"annual_income": None}, DEFAULTS)

        self.assertEqual(record["annual_income"], 55051.0)
        self.assertEqual(record["lead_score"], 0.49)

    def test_csv_strings_are_cast_to_numbers(self) -> None:
        record = normalize_record(
            {"interaction_count": "7", "lead_score": "0.74"}, DEFAULTS
        )

        self.assertEqual(record["interaction_count"], 7)
        self.assertIsInstance(record["interaction_count"], int)
        self.assertEqual(record["lead_score"], 0.74)


if __name__ == "__main__":
    unittest.main()
