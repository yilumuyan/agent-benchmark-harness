from typing import Any


def grade_result(result: dict[str, Any], expected: dict[str, Any]) -> dict[str, Any]:
    risk_ok = result.get("risk_level") == expected.get("risk_level")
    must_call = expected.get("must_call", [])
    called = result.get("_called_tools", [])
    tools_ok = all(tool in called for tool in must_call)
    return {
        "risk_ok": risk_ok,
        "tools_ok": tools_ok,
        "passed": risk_ok and tools_ok,
    }
