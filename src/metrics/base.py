from abc import ABC, abstractmethod

class BaseMetric(ABC):
    name: str
    description: str

    @abstractmethod
    def score(self, prediction, reference, context=None) -> float:
        pass
