import json
from pathlib import Path
from typing import Optional

from src.storage.schema import EvaluationResult


class ResultStore:
    def __init__(self, base_path: str = "results/runs"):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    def save(self, result: EvaluationResult) -> Path:
        path = self.base_path / f"{result.run_id}.json"
        with path.open("w", encoding="utf-8") as f:
            json.dump(result.model_dump(), f, indent=2)
        return path

    def load(self, run_id: str) -> Optional[EvaluationResult]:
        path = self.base_path / f"{run_id}.json"
        if not path.exists():
            return None
        with path.open("r", encoding="utf-8") as f:
            return EvaluationResult.model_validate(json.load(f))

    def list_runs(self) -> list[str]:
        return [p.stem for p in self.base_path.glob("*.json")]

