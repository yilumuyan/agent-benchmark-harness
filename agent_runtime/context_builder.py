from dataclasses import dataclass, field
from typing import Any

from agent_runtime.policy import Policy


@dataclass
class ChangeContext:
    task_id: str
    input: str
    mock_data: dict[str, Any]
    policy: Policy
    trace: list[dict[str, Any]] = field(default_factory=list)


def build_context(task: dict[str, Any], policy: Policy) -> ChangeContext:
    return ChangeContext(
        task_id=task["id"],
        input=task["input"],
        mock_data=task.get("mock", {}),
        policy=policy,
    )
