"""FastAPI service exposing the lead scorer."""

from __future__ import annotations

from fastapi import FastAPI

from lead_scoring.artifacts import DEFAULTS_PATH, PIPELINE_PATH, sha256_file
from lead_scoring.schemas import Health, Lead, Prediction
from lead_scoring.scorer import LeadScorer
from lead_scoring.settings import get_setting

# MODEL_PATH swapped only pipeline.bin, pairing it with the bundled medians.
if get_setting("MODEL_PATH", ""):
    raise RuntimeError(
        "MODEL_PATH is no longer supported; set ARTIFACTS_DIR to the folder with "
        "pipeline.bin, feature_defaults.json, and model_metadata.json."
    )

scorer = LeadScorer.from_artifacts()
MODEL_SHA256 = sha256_file(PIPELINE_PATH)
FEATURE_DEFAULTS_SHA256 = sha256_file(DEFAULTS_PATH)

app = FastAPI(title="ML Zoomcamp 2026 lead scoring")


@app.get("/health")
def health() -> Health:
    return Health(
        status="ok",
        model_sha256=MODEL_SHA256,
        feature_defaults_sha256=FEATURE_DEFAULTS_SHA256,
    )


@app.post("/predict")
def predict(lead: Lead) -> Prediction:
    return Prediction.model_validate(scorer.predict(lead.model_dump()))
