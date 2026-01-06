from src.models.base import BaseModel

class DeterministicMockModel(BaseModel):
    name = "mock-deterministic"
    description = "Deterministic mock LLM for evaluation testing"

    def generate(self, prompt: str, **kwargs) -> str:
        prompt = prompt.lower()

        if "capital of france" in prompt:
            return "Paris"
        if "2 + 2" in prompt:
            return "4"
        return "unknown"
