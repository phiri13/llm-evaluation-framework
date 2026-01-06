import yaml
from src.runners.config import EvaluationConfig


def load_config(path: str) -> EvaluationConfig:
    with open(path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    return EvaluationConfig(**raw)
