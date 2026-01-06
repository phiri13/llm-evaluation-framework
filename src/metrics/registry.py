from typing import Dict, Type
from src.metrics.base import BaseMetric

_METRIC_REGISTRY: Dict[str, Type[BaseMetric]] = {}


def register_metric(metric_cls: Type[BaseMetric]) -> None:
    name = metric_cls.name
    if not name:
        raise ValueError("Metric class must define a 'name' attribute")

    if name in _METRIC_REGISTRY:
        return  # idempotent, safe re-imports

    _METRIC_REGISTRY[name] = metric_cls


def get_metric(name: str) -> BaseMetric:
    if name not in _METRIC_REGISTRY:
        raise KeyError(
            f"Metric '{name}' not registered. "
            f"Available: {list(_METRIC_REGISTRY.keys())}"
        )
    return _METRIC_REGISTRY[name]()


def list_metrics() -> list[str]:
    return list(_METRIC_REGISTRY.keys())

