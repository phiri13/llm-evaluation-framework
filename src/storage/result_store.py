from pathlib import Path
import json

class ResultStore:
    """
    Handles saving evaluation results to disk.
    """

    @staticmethod
    def save(result: dict, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)


