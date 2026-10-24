from __future__ import annotations

import json

from homework.client import BASE_URL, get_json
from lead_scoring.artifacts import METADATA_PATH, read_json

result = get_json(f"{BASE_URL}/health")
metadata = read_json(METADATA_PATH)

print(json.dumps(result, indent=2))

assert result["status"] == "ok"
assert result["model_sha256"] == metadata["model_sha256"]
assert result["feature_defaults_sha256"] == metadata["feature_defaults_sha256"]
