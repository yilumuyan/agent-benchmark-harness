from typing import Any


class TraceRecorder:
    def __init__(self) -> None:
        self.steps: list[dict[str, Any]] = []

    def record(self, step: int, action: str, query: str, result: Any) -> None:
        self.steps.append(
            {
                "step": step,
                "action": action,
                "query": query,
                "result": result,
            }
        )
