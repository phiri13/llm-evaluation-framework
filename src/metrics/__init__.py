from src.metrics.registry import get_metric, list_metrics
from src.metrics.exact_match import ExactMatchMetric  # noqa: F401


class MetricRegistry:
    @staticmethod
    def get(name: str):
        return get_metric(name)

    @staticmethod
    def list():
        return list_metrics()


__all__ = ["MetricRegistry", "ExactMatchMetric"]

