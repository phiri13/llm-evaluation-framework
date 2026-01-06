from src.evaluation import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry
from src.storage import ResultStore


def test_result_storage_end_to_end():
    """Test result storage end-to-end."""
    
    # Get model and metric
    model = ModelRegistry.get("mock-deterministic")
    metric = MetricRegistry.get("exact_match")
    
    # Verify metric is not None
    assert metric is not None, "Metric returned None from registry"
    
    # Create runner
    runner = EvaluationRunner(model=model, metrics=[metric])
    
    # Run evaluation
    result = runner.run("data/raw/qa_sample_v1.json")

    # Save result
    store = ResultStore()
    path = store.save(result)
    
    assert path.exists()
    print(f"Result saved to: {path}")

    # Load result back
    loaded = store.load(result.run_id)
    assert loaded is not None
    assert loaded.run_id == result.run_id
    assert loaded.aggregate_scores == result.aggregate_scores

    print("Result storage test passed")


if __name__ == "__main__":
    test_result_storage_end_to_end()
