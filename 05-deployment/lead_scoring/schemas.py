"""Request and response bodies for the API."""

from __future__ import annotations

from pydantic import BaseModel


class Lead(BaseModel):
    lead_source: str | None = None
    industry: str | None = None
    employment_status: str | None = None
    location: str | None = None
    number_of_courses_viewed: int | None = None
    annual_income: float | None = None
    interaction_count: int | None = None
    lead_score: float | None = None


class Prediction(BaseModel):
    conversion_probability: float
    conversion: bool


class Health(BaseModel):
    status: str
    model_sha256: str
    feature_defaults_sha256: str
