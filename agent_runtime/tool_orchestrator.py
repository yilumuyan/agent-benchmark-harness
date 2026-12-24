from typing import Any

from agent_runtime.context_builder import ChangeContext
from agent_runtime.tool_router import get_tool


def execute_tool(ctx: ChangeContext, name: str, params: dict[str, Any]) -> dict[str, Any]:
    if name not in ctx.policy.allowed_tools:
        raise PermissionError(f"tool not allowed: {name}")
    tool = get_tool(name)
    return tool(ctx, **params)
