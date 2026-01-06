from typing import List
from src.datasets.loader import load_dataset
from src.models.base import BaseModel
from src.metrics.base import BaseMetric
from src.storage.schema import EvaluationResult


class EvaluationRunner:
    def __init__(
        self,
        model: BaseModel,
        metrics: List[BaseMetric],  # Now expects INSTANCES
    ):
        self.model = model
        self.metrics = metrics

    def run(self, dataset_path: str) -> EvaluationResult:
        dataset = load_dataset(dataset_path)

        results = []
        metric_totals = {metric.name: 0.0 for metric in self.metrics}

        for sample in dataset.samples:
            prediction = self.model.generate(sample.input)

            sample_scores = {}
            for metric in self.metrics:  # Already instances
                score = metric.score(
                    prediction=prediction,
                    reference=sample.expected_output,
                )
                sample_scores[metric.name] = score
                metric_totals[metric.name] += score

            results.append(
                {
                    "id": sample.id,
                    "input": sample.input,
                    "prediction": prediction,
                    "expected_output": sample.expected_output,
                    "scores": sample_scores,
                }
            )

        aggregate_scores = {
            name: total / len(dataset.samples)
            for name, total in metric_totals.items()
        }

        return EvaluationResult(
            model_name=self.model.name,
            dataset_name=dataset.name,
            num_samples=len(dataset.samples),
            aggregate_scores=aggregate_scores,
            sample_results=results,
            metadata={
                "model_metadata": self.model.metadata(),
                "metrics": [metric.name for metric in self.metrics],
            },
        )
