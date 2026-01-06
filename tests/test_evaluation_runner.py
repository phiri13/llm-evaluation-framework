from src.evaluation import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry, BaseMetric


def test_evaluation_runner_end_to_end():
    model = ModelRegistry.get("mock-deterministic")

    metric_cls = MetricRegistry["get"]("exact_match")
    metric = metric_cls()

    runner = EvaluationRunner(
        model=model,
        metrics=[metric],
    )

    report = runner.run("basic_qa_eval")

    assert report["num_samples"] == 2
    assert "aggregate_scores" in report
    assert "exact_match" in report["aggregate_scores"]

    # From earlier dataset: 1 correct, 1 incorrect → 0.5
    assert report["aggregate_scores"]["exact_match"] == 0.5

    print("Evaluation runner E2E test passed")


if __name__ == "__main__":
    test_evaluation_runner_end_to_end()
