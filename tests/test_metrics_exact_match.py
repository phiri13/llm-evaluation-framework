from src.metrics import MetricRegistry, ExactMatchMetric


def test_exact_match():
    """Test ExactMatchMetric directly."""
    metric = ExactMatchMetric()
    
    # Test exact match
    assert metric.score("Paris", "Paris") == 1.0
    assert metric.score("paris", "Paris") == 1.0
    assert metric.score("  Paris  ", "Paris") == 1.0
    
    # Test no match
    assert metric.score("London", "Paris") == 0.0
    
    # Test list of references
    assert metric.score("Paris", ["Paris", "paris"]) == 1.0
    assert metric.score("Berlin", ["Paris", "London"]) == 0.0
    
    print("All ExactMatch tests passed")


def test_metric_registry():
    """Test metric registry functionality."""
    # Get metric instance
    metric = MetricRegistry.get("exact_match")
    assert metric is not None
    assert isinstance(metric, ExactMatchMetric)
    assert metric.name == "exact_match"
    
    # Test the instance works
    assert metric.score("test", "test") == 1.0
    
    print("Metric registry test passed")


if __name__ == "__main__":
    test_exact_match()
    test_metric_registry()
