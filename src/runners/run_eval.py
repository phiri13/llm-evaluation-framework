import argparse
from src.runners.config_loader import load_config
from src.evaluation.runner import EvaluationRunner
from src.models import ModelRegistry
from src.metrics import MetricRegistry
from src.storage.result_store import save_result


def main():
    parser = argparse.ArgumentParser(description="Run LLM evaluation")
    parser.add_argument("--config", required=True, help="Path to eval config YAML")
    args = parser.parse_args()

    config = load_config(args.config)

    model = ModelRegistry.get(config.model_name)
    # Get metric INSTANCES
    metrics = [MetricRegistry.get(m) for m in config.metrics]

    runner = EvaluationRunner(model=model, metrics=metrics)
    result = runner.run(config.dataset_path)

    path = save_result(result, output_dir=config.output_dir)
    print(f"Evaluation completed. Result saved to {path}")


if __name__ == "__main__":
    main()
