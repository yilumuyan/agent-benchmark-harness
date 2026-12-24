from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from agent_runtime.context_builder import ChangeContext


@dataclass
class RuleResult:
    rule_code: str
    verdict: str  # PASS / WARN / BLOCK
    evidence: str
    metadata: dict[str, Any] = field(default_factory=dict)


class R2LivenessRule:
    """R2：资源存活性。简化版用 check_dependency 的 risk_level 判定。"""

    code = "R2"

    def evaluate(self, ctx: ChangeContext) -> RuleResult:
        data = ctx.mock_data.get("check_dependency", {})
        risk_level = data.get("risk_level", "low")
        if risk_level == "high":
            return RuleResult(
                rule_code=self.code,
                verdict="BLOCK",
                evidence=f"资源存活性检查失败：{data}",
                metadata=data,
            )
        if risk_level == "medium":
            return RuleResult(
                rule_code=self.code,
                verdict="WARN",
                evidence=f"资源存活性存在风险：{data}",
                metadata=data,
            )
        return RuleResult(
            rule_code=self.code,
            verdict="PASS",
            evidence=f"资源存活性正常：{data}",
            metadata=data,
        )


class R3FormatRule:
    """R3：格式合法性。支持空值、JSON、数值范围校验。"""

    code = "R3"

    def evaluate(self, ctx: ChangeContext) -> RuleResult:
        data = ctx.mock_data.get("validate_value", {})
        value = data.get("value")
        valid = data.get("valid", True)
        suggested_range = data.get("suggested_range")

        if value is None or value == "":
            return RuleResult(
                rule_code=self.code,
                verdict="BLOCK",
                evidence="参数值为空",
                metadata=data,
            )

        if valid is False:
            return RuleResult(
                rule_code=self.code,
                verdict="BLOCK",
                evidence=f"参数格式非法：{data.get('reason', 'unknown')}",
                metadata=data,
            )

        if isinstance(value, str) and value.strip().startswith("{"):
            try:
                json.loads(value)
            except json.JSONDecodeError as exc:
                return RuleResult(
                    rule_code=self.code,
                    verdict="BLOCK",
                    evidence=f"JSON 格式非法：{exc}",
                    metadata=data,
                )

        if suggested_range and isinstance(value, (int, float)):
            low, high = suggested_range
            if not (low <= value <= high):
                return RuleResult(
                    rule_code=self.code,
                    verdict="BLOCK",
                    evidence=f"数值越界：{value} 不在 [{low}, {high}]",
                    metadata=data,
                )

        return RuleResult(
            rule_code=self.code,
            verdict="PASS",
            evidence=f"参数格式合法：{value}",
            metadata=data,
        )


class RuleEngine:
    def __init__(self) -> None:
        self.rules = [R2LivenessRule(), R3FormatRule()]

    def evaluate(self, ctx: ChangeContext) -> list[RuleResult]:
        return [rule.evaluate(ctx) for rule in self.rules]

    @staticmethod
    def merge(results: list[RuleResult]) -> str:
        verdicts = {result.verdict for result in results}
        if "BLOCK" in verdicts:
            return "BLOCK"
        if "WARN" in verdicts:
            return "WARN"
        return "PASS"
