from src.metrics.registry import register_metric, get_metric, list_metrics
from src.metrics.registry import register_metric, get_metric, list_metrics
from src.metrics.exact_match import ExactMatchMetric
from src.metrics.f1_score import F1ScoreMetric

# Register all metrics
register_metric("exact_match", ExactMatchMetric)
register_metric("f1_score", F1ScoreMetric)


class MetricRegistry:
    """Backward-compatible facade."""
    get = staticmethod(get_metric)
    list = staticmethod(list_metrics)


__all__ = [
    "ExactMatchMetric",
    "F1ScoreMetric",
    "MetricRegistry",
    "get_metric",
    "list_metrics",
]
