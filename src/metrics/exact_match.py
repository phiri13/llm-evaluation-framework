from src.metrics.base import BaseMetric
from src.metrics.registry import register_metric


class ExactMatchMetric(BaseMetric):
    name = "exact_match"
    description = "Case-insensitive exact string match"

    def score(self, prediction, reference, context=None) -> float:
        if isinstance(reference, list):
            refs = [str(r).strip().lower() for r in reference]
        else:
            refs = [str(reference).strip().lower()]

        pred = str(prediction).strip().lower()
        return 1.0 if pred in refs else 0.0


# 🔥 CRITICAL: register at import time
register_metric(ExactMatchMetric)

