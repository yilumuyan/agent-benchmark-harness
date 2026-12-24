import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent_runtime.context_builder import ChangeContext
from agent_runtime.policy import Policy
from agent_runtime.rules import R2LivenessRule, R3FormatRule, RuleEngine


def make_ctx(mock_data):
    return ChangeContext(
        task_id="test",
        input="test",
        mock_data=mock_data,
        policy=Policy(allowed_tools=set()),
    )


class TestRules(unittest.TestCase):
    def test_r2_block(self):
        ctx = make_ctx({"check_dependency": {"risk_level": "high"}})
        result = R2LivenessRule().evaluate(ctx)
        self.assertEqual(result.verdict, "BLOCK")

    def test_r2_warn(self):
        ctx = make_ctx({"check_dependency": {"risk_level": "medium"}})
        result = R2LivenessRule().evaluate(ctx)
        self.assertEqual(result.verdict, "WARN")

    def test_r2_pass(self):
        ctx = make_ctx({"check_dependency": {"risk_level": "low"}})
        result = R2LivenessRule().evaluate(ctx)
        self.assertEqual(result.verdict, "PASS")

    def test_r3_empty_value_block(self):
        ctx = make_ctx({"validate_value": {"value": "", "valid": True}})
        result = R3FormatRule().evaluate(ctx)
        self.assertEqual(result.verdict, "BLOCK")

    def test_r3_invalid_json_block(self):
        ctx = make_ctx({"validate_value": {"value": "{bad json", "valid": True}})
        result = R3FormatRule().evaluate(ctx)
        self.assertEqual(result.verdict, "BLOCK")

    def test_r3_out_of_range_block(self):
        ctx = make_ctx(
            {
                "validate_value": {
                    "value": 100,
                    "valid": True,
                    "suggested_range": [1, 60],
                }
            }
        )
        result = R3FormatRule().evaluate(ctx)
        self.assertEqual(result.verdict, "BLOCK")

    def test_r3_pass(self):
        ctx = make_ctx(
            {
                "validate_value": {
                    "value": 30,
                    "valid": True,
                    "suggested_range": [1, 60],
                }
            }
        )
        result = R3FormatRule().evaluate(ctx)
        self.assertEqual(result.verdict, "PASS")

    def test_merge_block_priority(self):
        ctx = make_ctx(
            {
                "check_dependency": {"risk_level": "low"},
                "validate_value": {"value": "", "valid": True},
            }
        )
        results = RuleEngine().evaluate(ctx)
        self.assertEqual(RuleEngine.merge(results), "BLOCK")


if __name__ == "__main__":
    unittest.main()
