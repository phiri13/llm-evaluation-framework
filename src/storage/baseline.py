import json
from pathlib import Path
from typing import Optional
from src.storage.schema import EvaluationResult


class BaselineStore:
    """Manage baseline (reference) evaluation results."""
    
    def __init__(self, baselines_dir: str = "results/baselines"):
        self.baselines_dir = Path(baselines_dir)
        self.baselines_dir.mkdir(parents=True, exist_ok=True)
    
    def save_baseline(self, name: str, result: EvaluationResult) -> str:
        """Save a result as a named baseline."""
        filepath = self.baselines_dir / f"{name}.json"
        
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(result.model_dump(), f, indent=2)
        
        return str(filepath)
    
    def load_baseline(self, name: str) -> Optional[EvaluationResult]:
        """Load a baseline by name."""
        filepath = self.baselines_dir / f"{name}.json"
        
        if not filepath.exists():
            return None
        
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        return EvaluationResult(**data)
    
    def list_baselines(self) -> list[str]:
        """List all available baseline names."""
        return [f.stem for f in self.baselines_dir.glob("*.json")]
