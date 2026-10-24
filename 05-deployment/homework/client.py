"""API client; stdlib only so `python q6_test.py` needs no venv."""

from __future__ import annotations

import json
from typing import Any
from urllib.request import Request, urlopen

from lead_scoring.settings import get_setting

BASE_URL = get_setting("API_URL", "http://localhost:9696").rstrip("/")


def _send(request: Request) -> dict[str, Any]:
    with urlopen(request) as response:
        return json.load(response)


def get_json(url: str) -> dict[str, Any]:
    return _send(Request(url))


def post_json(url: str, payload: dict[str, Any]) -> dict[str, Any]:
    return _send(
        Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
    )
