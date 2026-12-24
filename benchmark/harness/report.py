from __future__ import annotations

from typing import Any


def build_report(task: dict[str, Any], result: dict[str, Any], steps: list[dict[str, Any]], grade: dict[str, Any], rules: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    return {
        "task_id": task["id"],
        "input": task["input"],
        "rules": rules or [],
        "result": result,
        "steps": steps,
        "grade": grade,
    }
