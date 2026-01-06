from src.models import ModelRegistry

def test_mock_model_generation():
    model = ModelRegistry.get("mock-deterministic")

    assert model.generate("What is the capital of France?") == "Paris"
    assert model.generate("2 + 2 = ?") == "4"
    assert model.generate("Who won the World Cup in 1950?") == "unknown"

if __name__ == "__main__":
    test_mock_model_generation()
    print("All mock model tests passed")
