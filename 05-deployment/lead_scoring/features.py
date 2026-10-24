"""Feature schema and the preprocessing shared by training and serving."""

from __future__ import annotations

from typing import Any

CATEGORICAL_FEATURES = (
    "lead_source",
    "industry",
    "employment_status",
    "location",
)
NUMERICAL_FEATURES = (
    "number_of_courses_viewed",
    "annual_income",
    "interaction_count",
    "lead_score",
)
INTEGER_FEATURES = frozenset({"number_of_courses_viewed", "interaction_count"})
FEATURES = CATEGORICAL_FEATURES + NUMERICAL_FEATURES
TARGET = "converted"


def normalize_record(
    raw: dict[str, Any], numeric_defaults: dict[str, float]
) -> dict[str, Any]:
    """Apply the training-time missing-value policy to one lead."""

    record: dict[str, Any] = {}
    for feature in CATEGORICAL_FEATURES:
        record[feature] = raw.get(feature) or "NA"

    for feature in NUMERICAL_FEATURES:
        value = raw.get(feature)
        if value is None or value == "":
            record[feature] = numeric_defaults[feature]
        elif feature in INTEGER_FEATURES:
            record[feature] = int(value)
        else:
            record[feature] = float(value)

    return record
