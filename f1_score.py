from src.metrics.base import BaseMetric


class F1ScoreMetric(BaseMetric):
    name = "f1_score"
    description = "Token-level F1 score"

    def score(self, prediction, reference, context=None) -> float:
        """Compute token-level F1 score."""
        if isinstance(reference, list):
            # For multiple references, use best F1
            scores = [self._compute_f1(prediction, ref) for ref in reference]
            return max(scores)
        return self._compute_f1(prediction, reference)
    
    def _compute_f1(self, pred: str, ref: str) -> float:
        """Compute F1 between two strings."""
        pred_tokens = set(pred.lower().split())
        ref_tokens = set(ref.lower().split())
        
        if not pred_tokens or not ref_tokens:
            return 0.0
        
        common = pred_tokens & ref_tokens
        
        if not common:
            return 0.0
        
        precision = len(common) / len(pred_tokens)
        recall = len(common) / len(ref_tokens)
        
        f1 = 2 * (precision * recall) / (precision + recall)
        return f1



