from typing import Dict, Type
from src.metrics.base import BaseMetric

_METRICS: Dict[str, Type[BaseMetric]] = {}


def register_metric(name: str, metric_cls: Type[BaseMetric]) -> None:
    """Register a metric class."""
    if name in _METRICS:
        raise ValueError(f"Metric '{name}' already registered")
    _METRICS[name] = metric_cls


def get_metric(name: str) -> BaseMetric:
    """Get a metric INSTANCE (not class)."""
    if name not in _METRICS:
        raise KeyError(f"Metric '{name}' not registered")
    return _METRICS[name]()  # Return INSTANCE


def list_metrics():
    """List all registered metric names."""
    return list(_METRICS.keys())
