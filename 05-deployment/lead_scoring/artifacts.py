"""Locations and file I/O for the model artifacts."""

from __future__ import annotations

import hashlib
import json
import pickle
from pathlib import Path
from typing import TYPE_CHECKING, Any

from lead_scoring.settings import PROJECT_DIR, get_setting

if TYPE_CHECKING:
    from sklearn.pipeline import Pipeline

# A relative ARTIFACTS_DIR resolves against PROJECT_DIR; an absolute one is used as is.
ARTIFACTS_DIR = PROJECT_DIR / get_setting("ARTIFACTS_DIR", "artifacts")
PIPELINE_PATH = ARTIFACTS_DIR / "pipeline.bin"
DEFAULTS_PATH = ARTIFACTS_DIR / "feature_defaults.json"
METADATA_PATH = ARTIFACTS_DIR / "model_metadata.json"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def load_pipeline(path: Path = PIPELINE_PATH) -> Pipeline:
    with path.open("rb") as model_file:
        return pickle.load(model_file)


def load_feature_defaults(path: Path = DEFAULTS_PATH) -> dict[str, float]:
    return read_json(path)
