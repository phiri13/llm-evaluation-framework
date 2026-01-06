from src.evaluation import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry


def test_evaluation_runner_end_to_end():
    model = ModelRegistry.get("mock-deterministic")
    metric = MetricRegistry.get("exact_match")

    runner = EvaluationRunner(
        model=model,
        metrics=[metric],
    )

    report = runner.run("data/raw/qa_sample_v1.json")

    assert report["num_samples"] == 2
    assert "aggregate_scores" in report
    assert "exact_match" in report["aggregate_scores"]

    print("Evaluation runner E2E test passed")


if __name__ == "__main__":
    test_evaluation_runner_end_to_end()
