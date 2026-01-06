from src.evaluation import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry


def test_multi_metric_evaluation():
    """Test evaluation with multiple metrics."""
    model = ModelRegistry.get("mock-deterministic")
    
    metrics = [
        MetricRegistry.get("exact_match"),
        MetricRegistry.get("f1_score"),
    ]

    runner = EvaluationRunner(
        model=model,
        metrics=metrics,
    )

    result = runner.run("data/raw/qa_sample_v1.json")

    # Should have both metrics
    assert "exact_match" in result.aggregate_scores
    assert "f1_score" in result.aggregate_scores
    
    print(f"Exact Match: {result.aggregate_scores['exact_match']}")
    print(f"F1 Score: {result.aggregate_scores['f1_score']}")
    
    # Each sample should have both scores
    for sample_result in result.sample_results:
        assert "exact_match" in sample_result["scores"]
        assert "f1_score" in sample_result["scores"]
    
    print("Multi-metric evaluation test passed")


if __name__ == "__main__":
    test_multi_metric_evaluation()

