import argparse
import sys
from src.runners.config_loader import load_config
from src.evaluation.runner import EvaluationRunner
from src.evaluation.regression import RegressionDetector, RegressionThreshold
from src.models import ModelRegistry
from src.metrics import MetricRegistry
from src.storage.result_store import save_result
from src.storage.baseline import BaselineStore


def main():
    parser = argparse.ArgumentParser(description="Run LLM evaluation")
    parser.add_argument("--config", required=True, help="Path to eval config YAML")
    parser.add_argument("--save-baseline", help="Save result as baseline with this name")
    args = parser.parse_args()

    config = load_config(args.config)

    # Load model and metrics
    model = ModelRegistry.get(config.model_name)
    metrics = [MetricRegistry.get(m) for m in config.metrics]

    # Run evaluation
    runner = EvaluationRunner(model=model, metrics=metrics)
    result = runner.run(config.dataset_path)

    # Save result
    path = save_result(result, output_dir=config.output_dir)
    print(f"Evaluation completed. Result saved to {path}")
    
    # Print scores
    print("\nAggregate Scores:")
    for metric, score in result.aggregate_scores.items():
        print(f"  {metric}: {score:.3f}")
    
    # Save as baseline if requested
    if args.save_baseline:
        baseline_store = BaselineStore()
        baseline_path = baseline_store.save_baseline(args.save_baseline, result)
        print(f"\nBaseline saved: {baseline_path}")
    
    # Check regression thresholds
    if config.thresholds:
        baseline = None
        if config.baseline_name:
            baseline_store = BaselineStore()
            baseline = baseline_store.load_baseline(config.baseline_name)
            if baseline:
                print(f"\nComparing against baseline: {config.baseline_name}")
        
        thresholds = [
            RegressionThreshold(**t.model_dump()) for t in config.thresholds
        ]
        detector = RegressionDetector(thresholds)
        regression_result = detector.check(result, baseline)
        
        if regression_result.passed:
            print("\nAll regression checks PASSED")
        else:
            print("\nRegression checks FAILED:")
            for failure in regression_result.failures:
                print(f"  - {failure}")
            sys.exit(1)  # Exit with error code for CI


if __name__ == "__main__":
    main()
