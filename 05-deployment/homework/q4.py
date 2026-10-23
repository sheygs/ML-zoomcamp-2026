from __future__ import annotations

from homework.client import BASE_URL, post_json
from homework.leads import Q4_LEAD

result = post_json(f"{BASE_URL}/predict", Q4_LEAD)

print(result)
print(f"Q4: {result['conversion_probability']:.3f}")
