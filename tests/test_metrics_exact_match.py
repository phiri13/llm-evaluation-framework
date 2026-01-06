from src.metrics import MetricRegistry


def test_exact_match_basic():
    """Test ExactMatchMetric basic functionality."""
    metric = MetricRegistry.get("exact_match")  # Returns instance
    
    # Test exact match
    assert metric.score("hello", "hello") == 1.0
    
    # Test mismatch
    assert metric.score("hello", "world") == 0.0
    
    # Test case insensitivity
    assert metric.score("Hello", "hello") == 1.0
    
    # Test list reference
    assert metric.score("hello", ["hello", "hi"]) == 1.0
    assert metric.score("goodbye", ["hello", "hi"]) == 0.0
    
    print("All ExactMatch tests passed")


def test_metric_registry():
    """Test metric registry."""
    metric = MetricRegistry.get("exact_match")
    assert hasattr(metric, "score")
    assert hasattr(metric, "name")
    assert metric.name == "exact_match"
    
    print("Metric registry test passed")


if __name__ == "__main__":
    test_exact_match_basic()
    test_metric_registry()
