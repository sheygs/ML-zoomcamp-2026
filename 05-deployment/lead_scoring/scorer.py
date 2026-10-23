"""Turn a raw lead into a conversion prediction."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any

from lead_scoring.artifacts import (
    DEFAULTS_PATH,
    PIPELINE_PATH,
    load_feature_defaults,
    load_pipeline,
)
from lead_scoring.features import normalize_record

if TYPE_CHECKING:
    from sklearn.pipeline import Pipeline

DECISION_THRESHOLD = 0.5


@dataclass(frozen=True)
class LeadScorer:
    """A fitted pipeline paired with the medians it was trained to impute."""

    pipeline: Pipeline
    numeric_defaults: dict[str, float]

    @classmethod
    def from_artifacts(
        cls, model_path: Path = PIPELINE_PATH, defaults_path: Path = DEFAULTS_PATH
    ) -> LeadScorer:
        return cls(load_pipeline(model_path), load_feature_defaults(defaults_path))

    def predict_probability(self, lead: dict[str, Any]) -> float:
        """Probability of the positive (converted) class."""
        record = normalize_record(lead, self.numeric_defaults)
        return float(self.pipeline.predict_proba([record])[0, 1])

    def predict(self, lead: dict[str, Any]) -> dict[str, Any]:
        probability = self.predict_probability(lead)
        return {
            "conversion_probability": round(probability, 6),
            "conversion": probability >= DECISION_THRESHOLD,
        }
