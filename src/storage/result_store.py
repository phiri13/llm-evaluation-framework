import json
import uuid
from pathlib import Path
from src.storage.schema import EvaluationResult


def save_result(result: EvaluationResult, output_dir: str = "results/runs") -> str:
    """Save evaluation result to JSON file."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    run_id = str(uuid.uuid4())
    filepath = Path(output_dir) / f"{run_id}.json"
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(result.model_dump(), f, indent=2)
    
    return str(filepath)


def load_result(filepath: str) -> EvaluationResult:
    """Load evaluation result from JSON file."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    return EvaluationResult(**data)
