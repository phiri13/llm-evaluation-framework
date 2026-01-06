from src.models.base import BaseModel
from src.models.registry import ModelRegistry
from src.models.mock import DeterministicMockModel

# Register default models
ModelRegistry.register(DeterministicMockModel())

__all__ = ["BaseModel", "ModelRegistry"]
