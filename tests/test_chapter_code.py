"""Run the code blocks printed in the book and check what they compute."""

from __future__ import annotations

import contextlib
import io
import re
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = (ROOT, ROOT / "en")


def python_blocks(path: Path, start: str = "", end: str | None = None) -> list[str]:
    text = path.read_text(encoding="utf-8")
    text = text[text.index(start):]
    if end:
        text = text[:text.index(end)]
    return re.findall(r"```python\n(.*?)```", text, re.S)


def run(blocks: list[str], name: str = "book_example") -> tuple[dict, str]:
    scope: dict = {"__name__": name}
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        for block in blocks:
            exec(compile(block, name, "exec", dont_inherit=True), scope)
    return scope, output.getvalue()


class AdvancedAgentContextTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scopes = []
        for root in EDITIONS:
            path = root / "09_agents/9.5_advanced_agent_context.md"
            scope, output = run(python_blocks(path, end="### 9.5.5"))
            cls.scopes.append((path, scope, output))

    def test_printed_output_matches_code(self):
        for path, _, output in self.scopes:
            self.assertIn(output.strip(), path.read_text(encoding="utf-8"))

    def test_lock_is_exclusive_until_released(self):
        for _, scope, _ in self.scopes:
            resolver = scope["ContextConflictResolver"]()
            resolver.priority_matrix = {"low": 1, "high": 9}
            resolver.resource_locks["order"] = "low"
            self.assertEqual(resolver.resolve_resource_conflict("high", "low", "order"), "low")
            with self.assertRaises(PermissionError):
                resolver.release_resource("high", "order")
            resolver.release_resource("low", "order")
            self.assertEqual(resolver.resolve_resource_conflict("low", "high", "order"), "high")

    def test_conflict_checks_do_not_depend_on_argument_order(self):
        for _, scope, _ in self.scopes:
            resolver = scope["ContextConflictResolver"]()
            approve, reject = {"permissions": ["can_approve"]}, {"permissions": ["can_reject"]}
            for pair in ((approve, reject), (reject, approve)):
                self.assertEqual(
                    resolver.detect_potential_conflict(*pair, "order"),
                    scope["ConflictType"].AUTHORITY_CONFLICT,
                )
            with self.assertRaises(ValueError):
                resolver.resolve_information_conflict("a", "b", "address", "X", "Y")

    def test_drift_separates_on_topic_from_off_topic_output(self):
        cases = (
            ("为CEO准备季度业绩报告", "已汇总季度营收，正在撰写业绩报告", "讨论员工食堂菜单"),
            ("Prepare a quarterly performance report for the CEO",
             "Drafting the quarterly performance report", "Planning the cafeteria menu"),
        )
        for _, scope, _ in self.scopes:
            for goal, on_topic, off_topic in cases:
                detector = scope["ContextDriftDetector"]()
                detector.set_initial_goal(goal)
                self.assertFalse(detector.detect_drift_alert(on_topic, 1)[0])
                self.assertTrue(detector.detect_drift_alert(off_topic, 2)[0])
                self.assertEqual(detector.get_drift_trend()["trend"], "drifting")
                context = f"{off_topic}\n{on_topic}"
                refocused = scope["ContextRefocuser"]().refocus_context(goal, context, 3, "-", "-")
                self.assertIn(on_topic, refocused)
                self.assertNotIn(off_topic, refocused)

    def test_every_strategy_controls_what_enters_the_context(self):
        rows = [{"id": f"R{i:03d}", "status": "已退款" if i == 150 else "正常"} for i in range(300)]
        expected = {
            "KEEP_ALL": lambda text: "R149" in text,
            "SUMMARIZE": lambda text: "R299" in text and "R149" not in text and "300" in text,
            "SAMPLE": lambda text: "R299" in text and "R149" not in text,
            "AGGREGATE": lambda text: '"unique_count": 300' in text and "R149" not in text,
            "FILTER_BY_RELEVANCE": lambda text: "R150" in text and "R149" not in text,
        }
        for _, scope, _ in self.scopes:
            for name, check in expected.items():
                manager = scope["ToolResultContextManager"](100_000)
                result = scope["ToolResult"]("query", {}, rows, 1, True)
                strategy = scope["ToolResultProcessingStrategy"][name]
                processed = manager.process_tool_result(result, strategy, "退款")
                context = manager.build_context_from_results()
                with self.subTest(strategy=name):
                    self.assertIn(processed["content"], context)
                    self.assertTrue(check(context), context[:400])

    def test_tool_context_keeps_newest_results_errors_and_budget(self):
        for _, scope, _ in self.scopes:
            manager = scope["ToolResultContextManager"](200)
            keep = scope["ToolResultProcessingStrategy"].KEEP_ALL
            manager.process_tool_result(scope["ToolResult"]("oldest", {}, "旧" * 90, 1, True), keep)
            manager.process_tool_result(scope["ToolResult"]("newest", {}, None, 1, False, "timeout"), keep)
            context = manager.build_context_from_results()
            self.assertIn("timeout", context)
            self.assertNotIn("oldest", context)
            self.assertLessEqual(scope["estimate_tokens"](context), 200)

    def test_memory_updates_and_sessions_survive(self):
        for _, scope, _ in self.scopes:
            with tempfile.TemporaryDirectory() as directory:
                store = scope["AgentMemoryPersistence"](str(Path(directory) / "memory.db"))
                store.save_memory("a", "m1", "old", "fact")
                store.save_memory("b", "m1", "other agent", "fact")
                created = store.load_memories("a")[0]["created_at"]
                store.save_memory("a", "m1", "new", "fact", data={"k": "值"})
                memory = store.load_memories("a")[0]
                self.assertEqual(
                    (memory["content"], memory["created_at"], memory["access_count"], memory["data"]),
                    ("new", created, 2, {"k": "值"}),
                )
                self.assertEqual(store.load_memories("b")[0]["content"], "other agent")

                store.save_session_context("a", "s/1", {"step": 1})
                store.save_session_context("a", "s_1", {"step": 9})
                store.save_session_context("a", "s/1", {"step": 2})
                self.assertEqual(store.load_session_context("a", "s/1"), {"step": 2})
                self.assertIsNone(store.load_session_context("b", "s/1"))
                store.complete_session("a", "s/1")
                self.assertEqual(store.cleanup_old_sessions(days_to_keep=-1), 1)
                self.assertEqual(store.load_session_context("a", "s_1"), {"step": 9})


class TokenEstimateTests(unittest.TestCase):
    # Real counts from the o200k_base and cl100k_base encodings; the larger one is kept.
    SAMPLES = (
        ("患者空腹血糖升高，建议两周后复查并记录饮食。", 32),
        ("The patient has elevated fasting glucose; repeat the test in two weeks.", 14),
        ("8273645 9182736 4455667", 11),
    )
    FILES = (
        "02_llm_basics/2.3_tokens.md",
        "03_framework/3.5_quantitative_evaluation.md",
        "09_agents/9.5_advanced_agent_context.md",
        "14_practice/14.7_runnable_code_examples.md",
    )

    def test_every_estimator_covers_real_counts(self):
        for root in EDITIONS:
            for name in self.FILES:
                blocks = [b for b in python_blocks(root / name) if "def estimate_tokens(" in b]
                self.assertTrue(blocks, name)
                for block in blocks:
                    source = re.search(r"def estimate_tokens\(.*?return math\.ceil\(cost\)\n", block, re.S)[0]
                    scope, _ = run(["import math\n" + source])
                    for text, real in self.SAMPLES:
                        with self.subTest(root=root, file=name, text=text):
                            self.assertGreaterEqual(scope["estimate_tokens"](text), real)

    def test_chinese_documents_respect_the_budget(self):
        document = {"id": "d", "content": "预算" * 500, "relevance_score": 0.9}  # 1,000 characters
        for root in EDITIONS:
            path = root / "14_practice/14.7_runnable_code_examples.md"
            blocks = python_blocks(path)
            with mock.patch.dict(sys.modules, {"openai": types.SimpleNamespace(OpenAI=mock.Mock())}):
                compression, _ = run([next(b for b in blocks if "class TokenLimitCompression" in b)])
            selector, _ = run([next(b for b in blocks if "class DynamicContextSelector" in b)])
            memory, _ = run([next(b for b in blocks if "class SimpleMemorySystem" in b)])

            limited = compression["TokenLimitCompression"](500).compress(document["content"])
            self.assertEqual(len(limited), 250)
            self.assertEqual(compression["TokenLimitCompression"](500).compress("短文"), "短文")

            select = selector["DynamicContextSelector"]()
            self.assertEqual(select.select_context("q", [document], 600), [])
            self.assertEqual(select.adaptive_selection_with_quality("q", [document], 600)[0], [])
            self.assertEqual(select.select_context("q", [document], 2100), [document])

            system = memory["SimpleMemorySystem"]()
            system.store_memory(document["content"])
            self.assertEqual(system.get_context_for_conversation("预算", max_tokens=600), "")
            self.assertIn("预算", system.get_context_for_conversation("预算", max_tokens=2100))


class CostCaseTests(unittest.TestCase):
    def test_case_study_costs_follow_from_traffic_and_prices(self):
        for root in EDITIONS:
            path = root / "12_production/12.2.7_cost_modeling_roi.md"
            scope, output = run(python_blocks(path))
            self.assertIn(output.strip(), path.read_text(encoding="utf-8"))
            price = scope["PRICING_MAP"][scope["MODEL"]]
            for metrics, input_tokens in ((scope["baseline"], 3000), (scope["optimized"], 1500)):
                expected = 500 * 30 * (
                    input_tokens * price.input_price_per_1k_tokens
                    + 300 * price.output_price_per_1k_tokens
                ) / 1000
                self.assertAlmostEqual(metrics["monthly_api_cost"], expected)

            # Business benefits must come from the caller: doubling the inputs doubles them.
            def benefits(factor):
                assumptions = dict(scope["business_assumptions"])
                assumptions["monthly_revenue"] *= factor
                return scope["analyzer"].estimate_context_engineering_roi(
                    "x", scope["baseline"], scope["optimized"], scope["optimization_cost"],
                    business_assumptions=assumptions,
                )["monthly_benefits"]

            self.assertAlmostEqual(benefits(2)["response_time_roi"], 2 * benefits(1)["response_time_roi"])


if __name__ == "__main__":
    unittest.main()
