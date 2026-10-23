"""Root entry point because the assignment runs `uvicorn predict:app`."""

from lead_scoring.api import app

__all__ = ["app"]
