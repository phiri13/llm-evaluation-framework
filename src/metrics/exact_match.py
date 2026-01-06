from src.metrics.base import BaseMetric


class ExactMatchMetric(BaseMetric):
    name = "exact_match"
    description = "Case-insensitive exact match score"

    def score(self, prediction, reference, context=None) -> float:
        if isinstance(reference, list):
            reference = [r.strip().lower() for r in reference]
        else:
            reference = [reference.strip().lower()]

        pred = prediction.strip().lower()
        return 1.0 if pred in reference else 0.0


