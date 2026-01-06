from src.metrics.base import BaseMetric
from src.metrics.registry import register_metric, get_metric, list_metrics
from src.metrics.exact_match import ExactMatchMetric


# Register all available metrics at module import
register_metric("exact_match", ExactMatchMetric)


# Public API - THIS MUST BE A CLASS, NOT A DICT
class MetricRegistry:
    """Central registry for accessing evaluation metrics."""
    
    @staticmethod
    def get(name: str) -> BaseMetric:
        """Get a metric instance by name."""
        return get_metric(name)
    
    @staticmethod
    def list() -> list[str]:
        """List all available metrics."""
        return list_metrics()


__all__ = [
    "BaseMetric",
    "MetricRegistry",
    "ExactMatchMetric",
]
