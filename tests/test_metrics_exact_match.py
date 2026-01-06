from src.metrics import MetricRegistry

def test_exact_match_basic():
    metric = MetricRegistry.get("exact_match")
    assert metric.score("Hello", "hello") == 1.0
    assert metric.score("Hello", "world") == 0.0

def test_exact_match_list_reference():
    metric = MetricRegistry.get("exact_match")
    assert metric.score("paris", ["london", "paris"]) == 1.0

if __name__ == "__main__":
    test_exact_match_basic()
    test_exact_match_list_reference()
    print("All ExactMatch tests passed")

