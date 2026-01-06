from typing import Dict, List, Optional
from pydantic import BaseModel, Field
from src.storage.schema import EvaluationResult


class RegressionThreshold(BaseModel):
    """Threshold for regression detection."""
    metric_name: str
    min_score: Optional[float] = None  # Absolute minimum
    max_drop: Optional[float] = None   # Max allowed decrease vs baseline


class RegressionResult(BaseModel):
    """Result of regression detection."""
    passed: bool
    failures: List[str] = Field(default_factory=list)
    metric_deltas: Dict[str, float] = Field(default_factory=dict)


class RegressionDetector:
    """Detect performance regressions in evaluation results."""
    
    def __init__(self, thresholds: List[RegressionThreshold]):
        self.thresholds = {t.metric_name: t for t in thresholds}
    
    def check(
        self,
        current: EvaluationResult,
        baseline: Optional[EvaluationResult] = None,
    ) -> RegressionResult:
        """Check if current result passes regression thresholds."""
        failures = []
        deltas = {}
        
        for metric_name, threshold in self.thresholds.items():
            if metric_name not in current.aggregate_scores:
                failures.append(f"Metric '{metric_name}' not found in results")
                continue
            
            current_score = current.aggregate_scores[metric_name]
            
            # Check absolute minimum
            if threshold.min_score is not None:
                if current_score < threshold.min_score:
                    failures.append(
                        f"{metric_name}: {current_score:.3f} < "
                        f"minimum {threshold.min_score:.3f}"
                    )
            
            # Check relative drop vs baseline
            if baseline and threshold.max_drop is not None:
                if metric_name in baseline.aggregate_scores:
                    baseline_score = baseline.aggregate_scores[metric_name]
                    drop = baseline_score - current_score
                    deltas[metric_name] = drop
                    
                    if drop > threshold.max_drop:
                        failures.append(
                            f"{metric_name}: dropped {drop:.3f} "
                            f"(baseline: {baseline_score:.3f}, "
                            f"current: {current_score:.3f}, "
                            f"max_drop: {threshold.max_drop:.3f})"
                        )
        
        return RegressionResult(
            passed=len(failures) == 0,
            failures=failures,
            metric_deltas=deltas,
        )
