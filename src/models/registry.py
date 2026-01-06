from typing import Dict
from src.models.base import BaseModel

class ModelRegistry:
    _models: Dict[str, BaseModel] = {}

    @classmethod
    def register(cls, model: BaseModel):
        if model.name in cls._models:
            raise ValueError(f"Model '{model.name}' already registered")
        cls._models[model.name] = model

    @classmethod
    def get(cls, name: str) -> BaseModel:
        if name not in cls._models:
            raise KeyError(f"Model '{name}' not registered")
        return cls._models[name]

    @classmethod
    def list(cls):
        return list(cls._models.keys())
