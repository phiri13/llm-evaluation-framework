import json
from pathlib import Path
from src.datasets.schema import EvaluationDataset



def load_dataset(path: str | Path) -> EvaluationDataset:
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    if path.suffix != ".json":
        raise ValueError("Only JSON datasets are supported")

    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    return EvaluationDataset.model_validate(raw)
