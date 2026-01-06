from typing import Any, Dict, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class EvaluationResult(BaseModel):
    run_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())

    model_name: str
    dataset_name: str
    num_samples: int

    aggregate_scores: Dict[str, float]
    sample_results: List[Dict[str, Any]]

    metadata: Dict[str, Any] = Field(default_factory=dict)

