from __future__ import annotations

import sys

from homework.client import BASE_URL, post_json
from homework.leads import Q4_LEAD

url = sys.argv[1] if len(sys.argv) > 1 else f"{BASE_URL}/predict"
result = post_json(url, Q4_LEAD)

assert set(result) == {"conversion_probability", "conversion"}
assert 0 <= result["conversion_probability"] <= 1
assert isinstance(result["conversion"], bool)
print(result)
print(f"Q6: {result['conversion_probability']:.3f}")
