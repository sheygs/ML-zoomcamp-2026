"""FastAPI service exposing the lead scorer."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

from lead_scoring.artifacts import DEFAULTS_PATH, PIPELINE_PATH, sha256_file
from lead_scoring.scorer import LeadScorer

MODEL_PATH = Path(os.getenv("MODEL_PATH", PIPELINE_PATH))
scorer = LeadScorer.from_artifacts(MODEL_PATH)
MODEL_SHA256 = sha256_file(MODEL_PATH)
FEATURE_DEFAULTS_SHA256 = sha256_file(DEFAULTS_PATH)

app = FastAPI(title="ML Zoomcamp 2026 lead scoring")


class Lead(BaseModel):
    lead_source: str | None = None
    industry: str | None = None
    employment_status: str | None = None
    location: str | None = None
    number_of_courses_viewed: int | None = None
    annual_income: float | None = None
    interaction_count: int | None = None
    lead_score: float | None = None


@app.get("/health")
def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "model_sha256": MODEL_SHA256,
        "feature_defaults_sha256": FEATURE_DEFAULTS_SHA256,
    }


@app.post("/predict")
def predict(lead: Lead) -> dict[str, Any]:
    return scorer.predict(lead.model_dump())
