from typing import List, Optional
from pydantic import BaseModel, Field


class ThresholdConfig(BaseModel):
    """Regression threshold configuration."""
    metric_name: str
    min_score: Optional[float] = None
    max_drop: Optional[float] = None


class EvaluationConfig(BaseModel):
    dataset_path: str = Field(..., description="Path to evaluation dataset")
    model_name: str = Field(..., description="Registered model name")
    metrics: List[str] = Field(..., description="Metric names to apply")
    output_dir: str = Field(default="results/runs")
    baseline_name: Optional[str] = Field(None, description="Baseline to compare against")
    thresholds: List[ThresholdConfig] = Field(default_factory=list)
