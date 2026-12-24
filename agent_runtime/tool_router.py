from typing import Any, Callable

from agent_runtime.context_builder import ChangeContext
from tools import mock_tools

ToolFn = Callable[[ChangeContext, ...], dict[str, Any]]

TOOL_REGISTRY: dict[str, ToolFn] = {
    "query_config": mock_tools.query_config,
    "check_route": mock_tools.check_route,
    "check_dependency": mock_tools.check_dependency,
    "validate_value": mock_tools.validate_value,
}


def get_tool(name: str) -> ToolFn:
    if name not in TOOL_REGISTRY:
        raise ValueError(f"unknown tool: {name}")
    return TOOL_REGISTRY[name]
