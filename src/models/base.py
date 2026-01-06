from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseModel(ABC):
    name: str
    description: str

    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate a model response from a prompt.
        Must be deterministic unless explicitly stated.
        """
        pass

    def metadata(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
        }
