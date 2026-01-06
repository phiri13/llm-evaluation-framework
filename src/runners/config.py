from typing import List
from pydantic import BaseModel, Field


class EvaluationConfig(BaseModel):
    dataset_path: str = Field(..., description="Path to evaluation dataset")
    model_name: str = Field(..., description="Registered model name")
    metrics: List[str] = Field(..., description="Metric names to apply")
    output_dir: str = Field(default="results/runs")
