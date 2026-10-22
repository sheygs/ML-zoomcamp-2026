from __future__ import annotations

import json
from urllib.request import urlopen

with urlopen("http://localhost:9696/health") as response:
    result = json.load(response)

print(json.dumps(result, indent=2))
assert result["status"] == "ok"
