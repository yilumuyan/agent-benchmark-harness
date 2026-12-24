from typing import Any

from agent_runtime.context_builder import ChangeContext
from agent_runtime.llm import MockLLMClient
from agent_runtime.tool_orchestrator import execute_tool
from agent_runtime.trace import TraceRecorder


def run(ctx: ChangeContext, llm: MockLLMClient) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    trace = TraceRecorder()
    for step in range(1, ctx.policy.max_tool_calls + 1):
        action = llm.next_action(ctx)
        if action["action"] == "final":
            return action["result"], trace.steps
        result = execute_tool(ctx, action["action"], action["params"])
        trace.record(step, action["action"], str(action["params"]), result)
    return {
        "risk_level": "unknown",
        "finding_type": "TOOL_LIMIT_EXCEEDED",
        "confidence": 0.0,
        "evidence": "tool call limit exceeded",
        "suggestion": "请检查任务复杂度或提高 maxToolCalls",
    }, trace.steps
