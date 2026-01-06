from typing import List, Dict, Any

from src.datasets.loader import load_dataset
from src.models.base import BaseModel
from src.metrics.base import Metric


class EvaluationRunner:
    def __init__(
        self,
        model: BaseModel,
        metrics: List[Metric],
    ):
        self.model = model
        self.metrics = metrics

    def run(self, dataset_name: str) -> Dict[str, Any]:
        dataset = load_dataset(dataset_name)

        results = []
        metric_totals = {metric.name: 0.0 for metric in self.metrics}

        for sample in dataset.samples:
            prediction = self.model.generate(sample.prompt)

            sample_scores = {}
            for metric in self.metrics:
                score = metric.compute(
                    predictions=[prediction],
                    references=[sample.expected_output],
                )
                sample_scores[metric.name] = score
                metric_totals[metric.name] += score

            results.append(
                {
                    "id": sample.id,
                    "prompt": sample.prompt,
                    "prediction": prediction,
                    "reference": sample.expected_output,
                    "scores": sample_scores,
                }
            )

        aggregate_scores = {
            name: total / len(dataset.samples)
            for name, total in metric_totals.items()
        }

        return {
            "model": self.model.metadata(),
            "dataset": dataset.name,
            "num_samples": len(dataset.samples),
            "aggregate_scores": aggregate_scores,
            "results": results,
        }
