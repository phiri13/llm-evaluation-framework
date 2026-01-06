from src.metrics.registry import register_metric, get_metric, list_metrics
from src.metrics.exact_match import ExactMatchMetric

# Explicit registration
register_metric("exact_match", ExactMatchMetric)


class MetricRegistry:
    """Backward-compatible facade."""
    get = staticmethod(get_metric)
    list = staticmethod(list_metrics)


__all__ = [
    "ExactMatchMetric",
    "MetricRegistry",
    "get_metric",
    "list_metrics",
]
