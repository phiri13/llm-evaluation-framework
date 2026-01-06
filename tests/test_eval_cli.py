import subprocess
import sys
import os


def test_eval_cli_runs():
    env = os.environ.copy()
    env["PYTHONPATH"] = os.getcwd()

    cmd = [
        sys.executable,
        "-m",
        "src.runners.run_eval",
        "--config",
        "configs/basic_eval.yaml",
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        env=env,
    )

    print("STDOUT:\n", result.stdout)
    if result.returncode != 0:
        print("STDERR:\n", result.stderr)

    assert result.returncode == 0
    assert "Evaluation completed" in result.stdout

    print("Eval CLI test passed")


if __name__ == "__main__":
    test_eval_cli_runs()
