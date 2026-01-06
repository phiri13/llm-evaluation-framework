from typing import Dict
from src.metrics.base import BaseMetric

class MetricRegistry:
    _metrics: Dict[str, BaseMetric] = {}

    @classmethod
    def register(cls, metric: BaseMetric):
        if metric.name in cls._metrics:
            raise ValueError(f"Metric '{metric.name}' already registered")
        cls._metrics[metric.name] = metric

    @classmethod
    def get(cls, name: str) -> BaseMetric:
        if name not in cls._metrics:
            raise KeyError(f"Metric '{name}' not found")
        return cls._metrics[name]

    @classmethod
    def list(cls):
        return list(cls._metrics.keys())
