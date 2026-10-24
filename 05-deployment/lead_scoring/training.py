"""Retrain the lead-scoring pipeline and write its artifacts."""

from __future__ import annotations

import argparse
import csv
import json
import pickle
import statistics
from pathlib import Path
from typing import Any

import sklearn
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline

from lead_scoring.artifacts import (
    DEFAULTS_PATH,
    METADATA_PATH,
    sha256_file,
    write_json,
)
from lead_scoring.features import (
    FEATURES,
    NUMERICAL_FEATURES,
    TARGET,
    normalize_record,
)
from lead_scoring.settings import PROJECT_DIR

DEFAULT_DATA = PROJECT_DIR.parent / "data" / "course_lead_scoring_2026.csv"
RANDOM_STATE = 42


def read_training_rows(path: Path) -> tuple[list[dict[str, str]], list[int]]:
    with path.open(newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))
    targets = [int(row[TARGET]) for row in rows]
    return rows, targets


def compute_numeric_defaults(rows: list[dict[str, str]]) -> dict[str, float]:
    """Training-set median of each numerical feature, ignoring blanks."""
    return {
        feature: statistics.median(
            float(row[feature]) for row in rows if row[feature] != ""
        )
        for feature in NUMERICAL_FEATURES
    }


def build_pipeline() -> Pipeline:
    return make_pipeline(
        DictVectorizer(),
        LogisticRegression(
            solver="liblinear",
            C=1.0,
            max_iter=1000,
            random_state=RANDOM_STATE,
        ),
    )


def save_pipeline(pipeline: Pipeline, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as model_file:
        pickle.dump(pipeline, model_file, protocol=pickle.HIGHEST_PROTOCOL)


def train(data_path: Path, model_path: Path) -> dict[str, Any]:
    """Fit and save the pipeline, defaults, and metadata; return the metadata."""
    rows, targets = read_training_rows(data_path)
    defaults = compute_numeric_defaults(rows)
    records = [normalize_record(row, defaults) for row in rows]

    pipeline = build_pipeline()
    pipeline.fit(records, targets)
    save_pipeline(pipeline, model_path)

    defaults_path = model_path.with_name(DEFAULTS_PATH.name)
    write_json(defaults_path, defaults)

    metadata = {
        "dataset": data_path.name,
        "dataset_sha256": sha256_file(data_path),
        "rows": len(records),
        "features": list(FEATURES),
        "target": TARGET,
        "model": "DictVectorizer + LogisticRegression(solver=liblinear, C=1.0)",
        "random_state": RANDOM_STATE,
        "scikit_learn": sklearn.__version__,
        "numeric_imputation": "training-set median",
        "numeric_defaults": defaults,
        "model_sha256": sha256_file(model_path),
        "feature_defaults_sha256": sha256_file(defaults_path),
    }
    write_json(model_path.with_name(METADATA_PATH.name), metadata)
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Train the ML Zoomcamp 2026 lead model"
    )
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument(
        "--model",
        type=Path,
        required=True,
        help="output path for pipeline.bin; keep it outside artifacts/, "
        "whose pipeline.bin is graded by checksum",
    )
    args = parser.parse_args()
    print(json.dumps(train(args.data, args.model), indent=2))


if __name__ == "__main__":
    main()
