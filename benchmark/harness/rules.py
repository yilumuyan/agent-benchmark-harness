from typing import Any


def apply_hard_rules(result: dict[str, Any], evidence_ok: bool) -> dict[str, Any]:
    result = dict(result)
    if not evidence_ok:
        result["confidence"] = 0.0
        result["risk_level"] = "warn"
        result["suggestion"] = "证据不足，降级为 WARN"
    return result
