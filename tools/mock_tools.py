from typing import Any

from agent_runtime.context_builder import ChangeContext


def query_config(ctx: ChangeContext, key: str) -> dict[str, Any]:
    return ctx.mock_data.get("query_config", {"key": key, "value": None})


def check_route(ctx: ChangeContext, service: str, endpoint: str) -> dict[str, Any]:
    return ctx.mock_data.get("check_route", {"service": service, "endpoint": endpoint, "reachable": True})


def check_dependency(ctx: ChangeContext, service: str) -> dict[str, Any]:
    return ctx.mock_data.get("check_dependency", {"service": service, "dependencies": [], "risk_level": "low"})


def validate_value(ctx: ChangeContext, key: str, value: str) -> dict[str, Any]:
    return ctx.mock_data.get("validate_value", {"key": key, "value": value, "valid": True})
