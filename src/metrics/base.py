from abc import ABC, abstractmethod
from typing import Any


class BaseMetric(ABC):
    """Base class for all evaluation metrics."""
    
    name: str = "base_metric"
    description: str = ""

    @abstractmethod
    def score(
        self,
        prediction: Any,
        reference: Any,
        context: Any = None,
    ) -> float:
        """
        Compute score for a single prediction-reference pair.
        
        Args:
            prediction: Model output
            reference: Ground truth
            context: Optional additional context
            
        Returns:
            Float score between 0.0 and 1.0
        """
        raise NotImplementedError
