from typing import Any

from agent_runtime.context_builder import ChangeContext


def verify_evidence(result: dict[str, Any], ctx: ChangeContext) -> bool:
    evidence = result.get("evidence", "")
    if not evidence:
        return False
    return "route not found" in evidence or "config.yaml" in evidence
