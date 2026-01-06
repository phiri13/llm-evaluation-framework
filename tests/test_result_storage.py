from src.evaluation import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry
from src.storage.result_store import save_result  # Correct import path


def test_result_storage_end_to_end():
    model = ModelRegistry.get("mock-deterministic")
    metric = MetricRegistry.get("exact_match")  # Instance

    runner = EvaluationRunner(
        model=model,
        metrics=[metric],
    )

    result = runner.run("data/raw/qa_sample_v1.json")

    # Save result
    path = save_result(result)
    print(f"Result saved to: {path}")

    # Assertions
    assert result.num_samples == 2
    assert "exact_match" in result.aggregate_scores

    print("Result storage test passed")


if __name__ == "__main__":
    test_result_storage_end_to_end()
