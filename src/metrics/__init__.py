from src.metrics.base import BaseMetric
from src.metrics.registry import MetricRegistry
from src.metrics.exact_match import ExactMatchMetric

# Pre-register metrics
MetricRegistry.register(ExactMatchMetric())

__all__ = ["BaseMetric", "MetricRegistry"]
