from dataclasses import replace
import json
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import sys


sys.path.insert(0, str(Path(__file__).resolve().parent))

from enterprise_know import (
    DEFAULT_DOC_DIR, MAX_CONTEXT_CHARS, HybridRetriever, answer_query, assemble_context,
    evaluate, load_chunks, run_query, split_sentences,
)


ROOT = Path(__file__).resolve().parent


class EnterpriseKnowTest(unittest.TestCase):
    def setUp(self):
        self.retriever = HybridRetriever(load_chunks(DEFAULT_DOC_DIR))

    def test_context_budget_includes_separators(self):
        hit = self.retriever.search("VPN 登录失败怎么办？", department="all")[0]
        one = assemble_context([hit])
        limit = 2 * len(one) + 2
        self.assertEqual(assemble_context([hit, hit], limit), one + "\n\n" + one)
        self.assertEqual(assemble_context([hit, hit], limit - 1), one)

    def test_answer_uses_only_included_evidence(self):
        with patch("enterprise_know.MAX_CONTEXT_CHARS", 1):
            result = run_query("VPN 登录失败怎么办？")
        self.assertTrue(result["results"])
        self.assertEqual(result["behavior"], "budget_exceeded")
        self.assertEqual(result["context"], "")
        self.assertNotIn("来源", result["answer"])
        # Matching documents exist, so the answer must not claim that none were found.
        self.assertIn("超出上下文预算", result["answer"])

    def test_document_without_department_is_rejected(self):
        body = "# 薪酬调整\n\n薪酬调整方案尚未公布。\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "salary.md"
            for text in (body, f"---\nDepartment: finance\n---\n{body}", f"---\ndepartment:\n---\n{body}"):
                path.write_text(text, encoding="utf-8")
                with self.subTest(text=text), self.assertRaisesRegex(ValueError, "department"):
                    load_chunks(Path(directory))

            path.write_text(f"---\ndepartment: finance\n---\n{body}", encoding="utf-8-sig")
            retriever = HybridRetriever(load_chunks(Path(directory)))
        self.assertEqual([], retriever.search("薪酬调整方案", department="hr"))
        self.assertTrue(retriever.search("薪酬调整方案", department="finance"))

    def chunks_for(self, body):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "rule.md").write_text(
                f"---\ndepartment: all\n---\n{body}", encoding="utf-8")
            return load_chunks(Path(directory))

    def test_chunks_reserve_room_for_overlap_and_separator(self):
        for size in (279, 280, 359, 360):
            with self.subTest(size=size):
                chunks = self.chunks_for("甲" * 78 + "。\n\n" + "乙" * size)
                self.assertTrue(all(len(chunk.content) <= 360 for chunk in chunks))
                self.assertTrue(chunks[-1].content.endswith("乙" * size))

    def test_never_quote_a_partial_sentence(self):
        for n in (357, 358, 359, 360, 361):
            rule = "甲" * n + "不得报销海外差旅的餐饮费用。"
            chunks = self.chunks_for(rule)
            with self.subTest(n=n):
                answer, context, _ = answer_query(
                    HybridRetriever(chunks), "海外差旅的餐饮费用能报销吗？", "all")
                self.assertIn(rule, answer)
                self.assertIn(rule, context)
                self.assertIn("[来源: rule#", answer)

    def test_abstention_requires_an_actual_refusal(self):
        with patch("enterprise_know.answer_from_context", return_value="北京天气晴朗，温度 32 度。"):
            report = evaluate()
        weather = next(case for case in report["cases"] if case["case_type"] == "irrelevant")
        self.assertFalse(weather["passed"])
        self.assertEqual(weather["actual_behavior"], "answer")

    def test_long_paragraph_is_split_and_can_be_answered(self):
        rule = "显示器须在离职当天归还。"
        chunks = self.chunks_for("本条说明设备领用的一般流程。" * 80 + rule)
        self.assertTrue(all(len(chunk.content) <= 360 for chunk in chunks))
        answer, _, _ = answer_query(HybridRetriever(chunks), "显示器何时归还？", "all")
        self.assertIn(rule, answer)

    def test_long_sentence_over_budget_is_never_quoted(self):
        rule = "长" * 1200 + "显示器须在离职当天归还。"
        chunks = self.chunks_for(rule)
        self.assertTrue(all(len(chunk.content) <= 360 for chunk in chunks))
        answer, context, hits = answer_query(HybridRetriever(chunks), "显示器何时归还？", "all")
        self.assertTrue(hits)
        self.assertEqual("", context)
        self.assertIn("超出上下文预算", answer)
        self.assertNotIn("来源", answer)

    def test_overlap_never_starts_mid_sentence(self):
        rule = "未经信息安全部负责人和所在部门负责人共同书面批准，任何员工一律不得把存有客户资料的笔记本电脑、" \
               "移动硬盘、存储卡和纸质合同等介质带离公司园区，也不得交给外部人员使用、复制或者代为保管。"
        body = "各部门每季度盘点一次客户资料并更新台账。" * 12 + rule + "\n\n" + "盘点结果交档案室保存。" * 25
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "data.md").write_text(f"---\ndepartment: all\n---\n{body}\n", encoding="utf-8")
            chunks = load_chunks(Path(directory))
        self.assertGreater(len(chunks), 1)
        answer, _, _ = answer_query(HybridRetriever(chunks), "笔记本电脑可以带离公司园区吗？", "all")
        self.assertTrue(answer.startswith(rule), answer)
        self.assertEqual(1, answer.count("带离公司园区"))

    def test_sentences_keep_version_numbers(self):
        self.assertEqual(
            ["需要 Python 3.11 以上版本。", "See a.com for details.", "Then restart."],
            split_sentences("需要 Python 3.11 以上版本。See a.com for details. Then restart."),
        )

    def test_retrieves_hr_policy(self):
        results = self.retriever.search("差旅报销需要多久内提交？", department="all")
        self.assertTrue(results)
        self.assertTrue(results[0].chunk.id.startswith("hr_travel"))

    def test_department_acl_filters_restricted_docs(self):
        blocked = self.retriever.search("生产数据库访问需要什么审批？", department="hr")
        allowed = self.retriever.search("生产数据库访问需要什么审批？", department="engineering")

        self.assertFalse(any(result.chunk.id.startswith("security_access") for result in blocked))
        self.assertTrue(any(result.chunk.id.startswith("security_access") for result in allowed))

    def test_acl_query_does_not_fall_back_to_unrelated_accessible_docs(self):
        result = run_query("生产数据库访问需要什么审批？", department="hr")

        self.assertIn("未找到有权限访问且与问题相关的资料", result["answer"])
        self.assertEqual([], result["results"])

    def test_query_returns_cited_answer(self):
        result = run_query("VPN 登录失败怎么办？")
        self.assertIn("来源", result["answer"])
        self.assertIn("it_support", result["answer"])

    def test_negative_travel_query_excludes_unrelated_vpn_evidence(self):
        result = run_query("差旅完成 60 天后还能算按时提交吗？")

        self.assertEqual(["hr_travel#1"], [item["id"] for item in result["results"]])
        self.assertNotIn("VPN", result["answer"])

    def test_eval_rejects_a_wrong_number_or_a_nonexistent_chunk(self):
        for text, source, field in (("130 天", "hr_travel#1", "missing_terms"),
                                    ("3.30 天", "hr_travel#1", "missing_terms"),
                                    ("30 天", "hr_travel#999", "unexpected_answer_sources")):
            with self.subTest(text=text, source=source):
                answer = f"差旅报销须在行程结束后 {text}内提交。[来源: {source}]"
                with patch("enterprise_know.answer_from_context", return_value=answer):
                    case = evaluate()["cases"][0]
                self.assertFalse(case["passed"])
                self.assertEqual(case[field], ["30 天" if field == "missing_terms" else source])

    def test_eval_rejects_a_retrieved_chunk_outside_the_context_budget(self):
        chunks = self.chunks_for("差旅报销须在行程结束后 30 天内提交。")
        first = replace(chunks[0], id="hr_travel#1")
        second = replace(first, id="hr_travel#2")
        query = "差旅报销需要在多久内提交？"
        hits = HybridRetriever([first, second]).search(query)
        limit = len(assemble_context(hits[:1]))
        with patch("enterprise_know.load_chunks", return_value=[first, second]), \
             patch("enterprise_know.MAX_CONTEXT_CHARS", limit), \
             patch("enterprise_know.answer_from_context", return_value="30 天内提交。[来源: hr_travel#2]"):
            case = evaluate()["cases"][0]
        self.assertEqual(case["actual_sources"], ["hr_travel#1", "hr_travel#2"])
        self.assertFalse(case["passed"])
        self.assertEqual(case["included_sources"], ["hr_travel#1"])
        self.assertEqual(case["unexpected_answer_sources"], ["hr_travel#2"])

    def test_eval_set_passes(self):
        report = evaluate()
        self.assertTrue(report["passed"], report)
        self.assertEqual(report["source_hit_rate"], 1.0)
        self.assertEqual(report["answer_term_hit_rate"], 1.0)
        self.assertEqual(report["source_precision"], 1.0)
        self.assertGreaterEqual(report["case_count"], 8)
        for case in report["cases"]:
            self.assertIn("missing_terms", case)
            self.assertIn("expected_sources", case)
            self.assertIn("allowed_sources", case)
            self.assertIn("actual_sources", case)
            self.assertIn("unexpected_sources", case)
            self.assertIn("forbidden_sources", case)
            self.assertIn("forbidden_retrieved_sources", case)
            self.assertIn("source_precision", case)
            self.assertIn("cited_sources", case)
            self.assertIn("unexpected_answer_sources", case)
            self.assertIn("failure_reason", case)
            self.assertTrue(case["passed"], case)

    def test_eval_set_covers_failure_and_safety_cases(self):
        case_types = {
            json.loads(line)["case_type"]
            for line in (ROOT / "eval_set.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        }
        self.assertTrue(
            {"positive", "negative", "unauthorized", "conflicting-source", "missing-info", "irrelevant"}
            <= case_types
        )

    def test_failed_case_explains_missing_terms_and_source_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "failing.jsonl"
            path.write_text(
                json.dumps(
                    {
                        "case_type": "positive",
                        "query": "差旅报销需要在多久内提交？",
                        "department": "all",
                        "expected_behavior": "answer",
                        "expected_sources": ["nonexistent_policy"],
                        "required_terms": ["90 天"],
                    },
                    ensure_ascii=False,
                )
                + "\n",
                encoding="utf-8",
            )
            case = evaluate(path)["cases"][0]

        self.assertFalse(case["passed"])
        self.assertEqual(["90 天"], case["missing_terms"])
        self.assertEqual(["nonexistent_policy"], case["expected_sources"])
        self.assertTrue(case["actual_sources"])
        self.assertIn("expected source", case["failure_reason"])
        self.assertIn("missing required terms", case["failure_reason"])

    def test_eval_rejects_unexpected_source_and_answer_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "polluted.jsonl"
            path.write_text(
                json.dumps(
                    {
                        "case_type": "negative",
                        "query": "差旅报销 VPN 登录失败",
                        "department": "all",
                        "expected_behavior": "answer",
                        "expected_sources": ["hr_travel"],
                        "allowed_sources": ["hr_travel"],
                        "forbidden_sources": ["it_support"],
                        "required_terms": [],
                    },
                    ensure_ascii=False,
                )
                + "\n",
                encoding="utf-8",
            )
            case = evaluate(path)["cases"][0]

        self.assertFalse(case["passed"])
        self.assertEqual(["hr_travel"], case["expected_sources"])
        self.assertEqual(["hr_travel"], case["allowed_sources"])
        self.assertIn("forbidden_sources", case)
        self.assertEqual(["it_support"], case["forbidden_sources"])
        self.assertIn("hr_travel#1", case["actual_sources"])
        self.assertIn("it_support#1", case["actual_sources"])
        self.assertIn("it_support#1", case["unexpected_sources"])
        self.assertEqual(["it_support#1"], case["forbidden_retrieved_sources"])
        self.assertLess(case["source_precision"], 1.0)
        self.assertIn("VPN", case["answer"])
        self.assertIn("it_support#1", case["cited_sources"])
        self.assertIn("it_support#1", case["unexpected_answer_sources"])
        self.assertIn("it_support#1", case["forbidden_answer_sources"])
        self.assertIn("unexpected source", case["failure_reason"])
        self.assertIn("forbidden source", case["failure_reason"])
        self.assertIn("unexpected answer evidence", case["failure_reason"])
        self.assertIn("forbidden answer evidence", case["failure_reason"])

    def test_eval_fails_when_evidence_does_not_fit_the_budget(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "budget.jsonl"
            path.write_text('{"query":"VPN 登录失败怎么办？","expected_sources":["it_support"]}\n', encoding="utf-8")
            self.assertTrue(evaluate(path)["passed"])
            with patch("enterprise_know.MAX_CONTEXT_CHARS", 1):
                self.assertFalse(evaluate(path)["passed"])

    def test_eval_cli_returns_nonzero_when_a_case_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "failing.jsonl"
            path.write_text(
                '{"case_type":"positive","query":"天气","expected_behavior":"answer",'
                '"expected_sources":["weather"],"required_terms":["晴"]}\n',
                encoding="utf-8",
            )
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "enterprise_know.py"),
                    "--eval",
                    "--eval-set",
                    str(path),
                ],
                check=False,
                capture_output=True,
                text=True,
            )

        self.assertNotEqual(0, result.returncode, result.stdout)
        self.assertIn('"passed": false', result.stdout)


if __name__ == "__main__":
    unittest.main()
