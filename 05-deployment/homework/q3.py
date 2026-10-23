from __future__ import annotations

from homework.leads import Q3_LEAD
from lead_scoring.scorer import LeadScorer

probability = LeadScorer.from_artifacts().predict_probability(Q3_LEAD)

print({"conversion_probability": round(probability, 6)})
print(f"Q3: {probability:.3f}")
