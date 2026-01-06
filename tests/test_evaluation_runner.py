from src.evaluation import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry


def test_evaluation_runner_end_to_end():
    model = ModelRegistry.get("mock-deterministic")
    
    # Get metric INSTANCE (not class)
    metric = MetricRegistry.get("exact_match")

    runner = EvaluationRunner(
        model=model,
        metrics=[metric],  # Pass instance directly
    )

    result = runner.run("data/raw/qa_sample_v1.json")

    # Dataset assertions
    assert result.num_samples == 2
    assert result.dataset_name == "basic_qa_eval"

    # Metric assertions
    assert "exact_match" in result.aggregate_scores
    print(f"[Test] Using metric: {metric.name}")
    print(f"[Test] Aggregate exact_match score: {result.aggregate_scores['exact_match']}")
    assert 0.0 <= result.aggregate_scores["exact_match"] <= 1.0

    print("Evaluation runner E2E test passed")


if __name__ == "__main__":
    test_evaluation_runner_end_to_end()
