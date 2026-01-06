from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field


TaskType = Literal[
    "qa",
    "summarization",
    "classification",
    "generation"
]


class EvaluationSample(BaseModel):
    id: str = Field(..., description="Unique sample identifier")
    task: TaskType
    input: str = Field(..., description="Model input / prompt")
    expected_output: Any = Field(
        ...,
        description="Ground truth (string, label, or structured)"
    )
    metadata: Dict[str, Any] = Field(
        default_factory=dict,
        description="Optional sample-level metadata"
    )


class EvaluationDataset(BaseModel):
    name: str
    version: str
    task: TaskType
    description: Optional[str] = None
    samples: List[EvaluationSample]

    def size(self) -> int:
        return len(self.samples)
