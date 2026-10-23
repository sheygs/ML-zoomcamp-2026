"""API client; stdlib only so `python q6_test.py` needs no venv."""

from __future__ import annotations

import json
from typing import Any
from urllib.request import Request, urlopen

BASE_URL = "http://localhost:9696"


def get_json(url: str) -> dict[str, Any]:
    with urlopen(url) as response:
        return json.load(response)


def post_json(url: str, payload: dict[str, Any]) -> dict[str, Any]:
    request = Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request) as response:
        return json.load(response)
