from typing import Any

from agent_runtime.context_builder import build_context
from agent_runtime.llm import MockLLMClient
from agent_runtime.loop import run
from agent_runtime.policy import Policy
from agent_runtime.rules import RuleEngine
from benchmark.harness.evidence_verifier import verify_evidence
from benchmark.harness.grader import grade_result
from benchmark.harness.report import build_report
from benchmark.harness.rules import apply_hard_rules


def run_task(task: dict[str, Any], policy: Policy) -> dict[str, Any]:
    ctx = build_context(task, policy)
    rule_results = RuleEngine().evaluate(ctx)
    rule_verdict = RuleEngine.merge(rule_results)
    rules_payload = [
        {"rule_code": r.rule_code, "verdict": r.verdict, "evidence": r.evidence}
        for r in rule_results
    ]

    if rule_verdict == "BLOCK":
        result = {
            "risk_level": "block",
            "finding_type": "RULE_BLOCK",
            "confidence": 1.0,
            "evidence": "; ".join(r.evidence for r in rule_results if r.verdict == "BLOCK"),
            "suggestion": "确定性规则已拦截，无需进入 LLM 分析",
            "_called_tools": [],
        }
        grade = grade_result(result, task.get("expected", {}))
        return build_report(task, result, [], grade, rules_payload)

    llm = MockLLMClient(task)
    result, steps = run(ctx, llm)
    result["_called_tools"] = [step["action"] for step in steps]
    evidence_ok = verify_evidence(result, ctx)
    result = apply_hard_rules(result, evidence_ok)
    grade = grade_result(result, task.get("expected", {}))
    return build_report(task, result, steps, grade, rules_payload)
