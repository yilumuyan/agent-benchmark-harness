from typing import Any

from agent_runtime.context_builder import ChangeContext


class MockLLMClient:
    """确定性 Mock LLM，用于 Step 1 端到端验证。"""

    def __init__(self, task: dict[str, Any]) -> None:
        self.task = task
        self.call_count = 0

    def next_action(self, ctx: ChangeContext) -> dict[str, Any]:
        self.call_count += 1
        if self.call_count == 1:
            return {"action": "query_config", "params": {"key": "service-a.timeout"}}
        if self.call_count == 2:
            return {"action": "check_route", "params": {"service": "service-a", "endpoint": "/api"}}
        return {
            "action": "final",
            "result": {
                "risk_level": "high",
                "finding_type": "UNREACHABLE_PATH",
                "confidence": 0.9,
                "evidence": "config.yaml:12 - timeout 从 3s 改为 30s；check_route 返回 route not found",
                "suggestion": "建议先修复路由后再变更",
            },
        }
