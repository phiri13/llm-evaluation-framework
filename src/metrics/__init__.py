from src.metrics.registry import register_metric, get_metric, list_metrics
from src.metrics.exact_match import ExactMatchMetric

# Register metrics ONCE
register_metric("exact_match", ExactMatchMetric)


class MetricRegistry:
    get = staticmethod(get_metric)
    list = staticmethod(list_metrics)


__all__ = [
    "ExactMatchMetric",
    "MetricRegistry",
]

