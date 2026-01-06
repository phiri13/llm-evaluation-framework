from src.evaluation.regression import RegressionDetector, RegressionThreshold
from src.storage.schema import EvaluationResult


def test_regression_detection():
    """Test regression detection logic."""
    
    # Create baseline result
    baseline = EvaluationResult(
        model_name="test-model",
        dataset_name="test-dataset",
        num_samples=10,
        aggregate_scores={"exact_match": 0.8, "f1_score": 0.75},
        sample_results=[],
        metadata={},
    )
    
    # Create current result (slightly worse)
    current = EvaluationResult(
        model_name="test-model",
        dataset_name="test-dataset",
        num_samples=10,
        aggregate_scores={"exact_match": 0.7, "f1_score": 0.70},
        sample_results=[],
        metadata={},
    )
    
    # Test with strict thresholds (should fail)
    thresholds = [
        RegressionThreshold(metric_name="exact_match", max_drop=0.05),
        RegressionThreshold(metric_name="f1_score", max_drop=0.03),
    ]
    detector = RegressionDetector(thresholds)
    result = detector.check(current, baseline)
    
    assert not result.passed
    assert len(result.failures) == 2
    print("Strict threshold test passed (correctly failed)")
    
    # Test with lenient thresholds (should pass)
    thresholds = [
        RegressionThreshold(metric_name="exact_match", max_drop=0.15),
        RegressionThreshold(metric_name="f1_score", max_drop=0.10),
    ]
    detector = RegressionDetector(thresholds)
    result = detector.check(current, baseline)
    
    assert result.passed
    print("Lenient threshold test passed")
    
    print("\nAll regression tests passed")


if __name__ == "__main__":
    test_regression_detection()
