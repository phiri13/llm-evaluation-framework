from src.evaluation import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry


def test_evaluation_runner_end_to_end():
    """End-to-end evaluation runner test."""
    
    # Get model and metric
    model = ModelRegistry.get("mock-deterministic")
    metric = MetricRegistry.get("exact_match")
    
    # Verify metric is valid
    assert metric is not None, "Metric should not be None"
    assert hasattr(metric, 'name'), "Metric should have 'name' attribute"
    print(f"[Test] Using metric: {metric.name}")

    # Create runner
    runner = EvaluationRunner(
        model=model,
        metrics=[metric],
    )

    # Run evaluation
    result = runner.run("data/raw/qa_sample_v1.json")

    # Assertions
    assert result.num_samples == 2
    assert result.dataset_name == "basic_qa_eval"
    assert "exact_match" in result.aggregate_scores
    
    # Show actual score
    actual = result.aggregate_scores["exact_match"]
    print(f"[Test] Aggregate exact_match score: {actual}")
    
    # Verify it's a valid score
    assert 0.0 <= actual <= 1.0

    print("Evaluation runner E2E test passed")


if __name__ == "__main__":
    test_evaluation_runner_end_to_end()
