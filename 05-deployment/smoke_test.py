from __future__ import annotations

from homework.leads import Q4_LEAD
from lead_scoring.scorer import LeadScorer

scorer = LeadScorer.from_artifacts()
first = scorer.predict_probability(Q4_LEAD)
second = scorer.predict_probability(Q4_LEAD)

assert 0 < first < 1
assert first == second

print(scorer.predict(Q4_LEAD))
