import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent_runtime.policy import Policy
from benchmark.harness.runner import run_task
from benchmark.harness.task_loader import load_tasks


def main() -> None:
    tasks = load_tasks("benchmark/dataset/tasks.json")
    policy = Policy(
        allowed_tools={"query_config", "check_route", "check_dependency", "validate_value"},
        max_tool_calls=15,
        max_depth=4,
        timeout_seconds=15,
    )
    for task in tasks:
        report = run_task(task, policy)
        print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
