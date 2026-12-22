from __future__ import annotations

import ast
import re
import tempfile
import unittest
from datetime import date
from pathlib import Path

import check_project_rules as rules


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "appendix" / "volatile_facts.md"


class VolatileFactsTests(unittest.TestCase):
    def write_ledger(
        self,
        directory: str,
        *,
        verified: str = "2026-07-10",
        expires: str = "2026-08-09",
        ttl: int = 30,
        status: str = "current",
    ) -> Path:
        path = Path(directory) / "facts.md"
        path.write_text(
            "# Facts\n\n"
            f"> `verified_at`: {verified} · `expires_at`: {expires} · `ttl_days`: {ttl}\n\n"
            f"<!-- volatile-status: id=models status={status} -->\n",
            encoding="utf-8",
        )
        return path

    def check(self, path: Path, today: date) -> list[str]:
        self.assertTrue(
            hasattr(rules, "check_volatile_facts"),
            "check_project_rules.py must define check_volatile_facts()",
        )
        return rules.check_volatile_facts(path, today)

    def test_valid_30_day_ledger_is_current_through_expiry(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_ledger(directory)
            self.assertEqual(self.check(path, date(2026, 7, 10)), [])
            self.assertEqual(self.check(path, date(2026, 8, 9)), [])

    def test_future_verification_and_expired_ledgers_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            future = self.write_ledger(directory, verified="2026-07-11", expires="2026-08-10")
            self.assertTrue(any("future" in issue for issue in self.check(future, date(2026, 7, 10))))
            expired = self.write_ledger(directory, verified="2026-06-09", expires="2026-07-09")
            self.assertTrue(any("expired" in issue for issue in self.check(expired, date(2026, 7, 10))))

    def test_ttl_must_be_exactly_30_days(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_ledger(directory, expires="2026-09-08", ttl=60)
            issues = self.check(path, date(2026, 7, 10))
            self.assertTrue(any("30 days" in issue for issue in issues), issues)

    def test_open_conflict_fails_and_resolved_conflict_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            open_path = self.write_ledger(directory, status="open-conflict")
            self.assertTrue(any("unresolved conflict" in issue for issue in self.check(open_path, date(2026, 7, 10))))
            resolved = self.write_ledger(directory, status="resolved-conflict")
            self.assertEqual(self.check(resolved, date(2026, 7, 10)), [])

    def test_repository_snapshot_tracks_current_catalog_and_resolved_openai_transition(self):
        text = LEDGER.read_text(encoding="utf-8")
        # The header dates are deliberately NOT pinned to literals here: pinning
        # them turned every legitimate ledger refresh into a test failure. Assert
        # the header *shape* instead, and let check_volatile_facts() below own the
        # verified_at/expires_at/ttl arithmetic.
        self.assertRegex(
            text,
            r"`verified_at`: \d{4}-\d{2}-\d{2} · `expires_at`: \d{4}-\d{2}-\d{2} · `ttl_days`: 30",
            "ledger header must carry a verified_at · expires_at · ttl_days: 30 triple",
        )
        for marker in (
            "id=openai-models status=current",
            "id=openai-gpt-5-6-availability status=resolved-conflict",
            "GPT-5.6 Sol",
            "GPT-5.6 Terra",
            "GPT-5.6 Luna",
            "GPT-5.3-Codex",
            "Claude Fable 5",
            "Claude Sonnet 5",
            "Claude Opus 5",
            "Gemini 3.5 Flash",
            "GPT-6.1 Sol",
            "`claude-opus-5-6`",
            "`claude-sonnet-5-6`",
            "已于 2026-10-01 宣布弃用",
            "https://developers.openai.com/api/docs/models",
            "https://developers.openai.com/api/docs/models/gpt-5.6-sol",
            "https://developers.openai.com/api/docs/models/gpt-5.6-terra",
            "https://developers.openai.com/api/docs/models/gpt-5.6-luna",
            "https://developers.openai.com/api/docs/changelog",
            "https://openai.com/index/previewing-gpt-5-6-sol/",
            "2026-06-26",
            "2026-07-09",
            "https://www.anthropic.com/news/redeploying-fable-5",
            "https://www.anthropic.com/news/claude-sonnet-5",
            "https://aistudio.google.com/docs/models/gemini-3.5-flash",
        ):
            self.assertIn(marker, text)
        current_snapshot = text.split("## E.1 当前模型快照", 1)[1].split("## E.2 冲突记录", 1)[0]
        for current_source in (
            "https://developers.openai.com/api/docs/models",
            "https://developers.openai.com/api/docs/models/gpt-5.6-sol",
            "https://developers.openai.com/api/docs/models/gpt-5.6-terra",
            "https://developers.openai.com/api/docs/models/gpt-5.6-luna",
        ):
            self.assertIn(current_source, current_snapshot)
        for stale_claim in ("推荐生产旗舰模型 GPT-5.5", "受信合作方开放的 preview", "Opus 4.8 是当前旗舰"):
            self.assertNotIn(stale_claim, current_snapshot)
        conflict_record = text.split("## E.2 冲突记录", 1)[1].split("## E.3 其他快变事实入口", 1)[0]
        for transition_evidence in (
            "id=openai-gpt-5-6-availability status=resolved-conflict",
            "https://openai.com/index/previewing-gpt-5-6-sol/",
            "https://developers.openai.com/api/docs/changelog",
            "2026-06-26",
            "2026-07-09",
            "后续",
            "取代",
        ):
            self.assertIn(transition_evidence, conflict_record)
        # Check the real ledger as of its OWN verified_at rather than a hardcoded
        # date. This line used to pin 2026-07-10, which meant every legitimate
        # ledger refresh failed here with "verified_at is in the future" — a third
        # hidden date pin on top of the two in the marker list above.
        stamped = re.search(r"`verified_at`:\s*(\d{4})-(\d{2})-(\d{2})", text)
        self.assertIsNotNone(stamped, "ledger header must carry verified_at")
        self.assertEqual(self.check(LEDGER, date(*(int(g) for g in stamped.groups()))), [])

    def test_mythos_access_is_current_across_chapters_and_keeps_restoration_history(self):
        current_surfaces = {
            "2.4": (ROOT / "02_llm_basics" / "2.4_model_comparison.md").read_text(encoding="utf-8"),
        }
        ledger = LEDGER.read_text(encoding="utf-8")
        current_surfaces["ledger current snapshot"] = ledger.split(
            "## E.1 当前模型快照", 1
        )[1].split("## E.2 冲突记录", 1)[0]

        for label, text in current_surfaces.items():
            with self.subTest(surface=label):
                for marker in ("Mythos 5", "非普遍可用", "验证计划"):
                    self.assertIn(marker, text)
                self.assertRegex(text, r"(有限|邀请|受限).{0,8}(开放|可用)")
                self.assertNotIn("已恢复正常提供", text)

        conflict_record = ledger.split("## E.2 冲突记录", 1)[1].split(
            "## E.3 其他快变事实入口", 1
        )[0]
        for marker in ("2026-07-01", "一组美国机构", "当前模型文档"):
            self.assertIn(marker, conflict_record)

    def test_main_checker_enforces_volatile_facts(self):
        source = (ROOT / "check_project_rules.py").read_text(encoding="utf-8")
        self.assertIn("issues.extend(check_volatile_facts())", source)


class ContextBudgetTests(unittest.TestCase):
    def test_complete_prompt_fits_and_skipped_sources_are_excluded(self):
        for root in (ROOT, ROOT / "en"):
            with self.subTest(root=root):
                text = (root / "14_practice/14.7_runnable_code_examples.md").read_text()
                code = text.split("```python", 1)[1].split("```", 1)[0]
                scope = {"__name__": __name__}
                exec(code, scope)
                assemble = scope["ContextAssembler"]
                hit = scope["RetrievalResult"]
                doc = scope["Document"]
                short = hit(doc("a", "abc", {}), 0.5)
                long = hit(doc("b", "x" * 120, {}), 0.9)
                prompt, _ = assemble().assemble_context([short], "Q")
                budget = len(prompt)
                exact = assemble(budget).assemble_context([long, short], "Q")
                self.assertEqual(exact, (prompt, [short]))
                smaller, included = assemble(budget - 1).assemble_context([short], "Q")
                self.assertLessEqual(len(smaller), budget - 1)
                self.assertEqual(included, [])
                with self.assertRaises(ValueError):
                    assemble(1).assemble_context([], "Q")


class LongHorizonContractTests(unittest.TestCase):
    def test_control_contract_has_all_six_fields(self):
        text = (ROOT / "10_advanced" / "10.8_long_horizon_tasks.md").read_text(encoding="utf-8").lower()
        for field in ("trigger", "goal", "verification", "stop", "memory", "human gate"):
            self.assertIn(field, text)

    def test_context_harness_external_loop_chapter_and_navigation_exist(self):
        chapter = ROOT / "10_advanced" / "10.9_context_harness_external_loop.md"
        self.assertTrue(chapter.is_file())
        text = chapter.read_text(encoding="utf-8")
        for marker in ("Context", "Harness", "External Loop", "控制契约", "人类门控"):
            self.assertIn(marker, text)
        summary = (ROOT / "SUMMARY.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        advanced = (ROOT / "10_advanced" / "README.md").read_text(encoding="utf-8")
        relative = "10_advanced/10.9_context_harness_external_loop.md"
        self.assertIn(relative, summary)
        self.assertIn(relative, readme)
        self.assertIn("10.9_context_harness_external_loop.md", advanced)

    def test_model_comparison_routes_volatile_claims_to_ledger(self):
        # Versions, prices, and access states live only in the ledger.
        versioned = r"GPT-\d|(?:Opus|Sonnet|Haiku|Fable) \d|Gemini \d|\$\d"
        for root in (ROOT, ROOT / "en"):
            for name in ("2.1_how_llm_works.md", "2.4_model_comparison.md"):
                with self.subTest(root=root, name=name):
                    text = (root / "02_llm_basics" / name).read_text(encoding="utf-8")
                    self.assertIn("../appendix/volatile_facts.md", text)
                    self.assertNotRegex(text.replace("GPT-3", ""), versioned)
            ledger = (root / "appendix/volatile_facts.md").read_text(encoding="utf-8")
            for marker in ("GPT-6.1 Sol", "Claude Sonnet 5.6", "Claude Opus 5.6"):
                self.assertIn(marker, ledger)


class BookStructureTests(unittest.TestCase):
    """Navigation, figures, terms, and code stay aligned across the book and its two editions."""

    EDITIONS = (ROOT, ROOT / "en")

    def pages(self, root: Path) -> list[Path]:
        return sorted(root.glob("[0-9]*/*.md")) + sorted((root / "appendix").glob("*.md"))

    def test_table_of_contents_matches_page_titles(self):
        for root in self.EDITIONS:
            entries = re.findall(r"\[([^\]]+)\]\(([^)#]+\.md)\)", (root / "SUMMARY.md").read_text(encoding="utf-8"))
            self.assertGreater(len(entries), 80)
            for title, target in entries:
                heading = (root / target).read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
                with self.subTest(target=target):
                    self.assertEqual(title, heading)

    def test_figures_are_numbered_without_gaps(self):
        numbers = []
        for root in self.EDITIONS:
            found: dict[str, list[int]] = {}
            for page in self.pages(root):
                for chapter, number in re.findall(
                    r"^\**(?:图|Figure) (\d+)-(\d+)[.：:]", page.read_text(encoding="utf-8"), re.M
                ):
                    found.setdefault(chapter, []).append(int(number))
            for chapter, listed in found.items():
                with self.subTest(root=root, chapter=chapter):
                    self.assertEqual(sorted(listed), list(range(1, len(listed) + 1)))
            numbers.append({chapter: sorted(listed) for chapter, listed in found.items()})
        self.assertTrue(numbers[0])
        self.assertEqual(numbers[0], numbers[1])

    def test_every_image_is_used(self):
        for root in self.EDITIONS:
            text = "".join(page.read_text(encoding="utf-8") for page in self.pages(root))
            images = [image.name for image in (root / "_images").iterdir() if image.suffix == ".svg"]
            self.assertTrue(images)
            self.assertEqual([name for name in images if name not in text], [])

    def test_retired_terms_do_not_return(self):
        for page in self.pages(ROOT):
            self.assertNotRegex(page.read_text(encoding="utf-8"), r"驭具|驾驭系统|首字延迟", page)

    def test_glossary_has_the_same_number_of_entries(self):
        counts = [
            len(re.findall(r"^\*\*.+\*\*$", (root / "appendix/glossary.md").read_text(encoding="utf-8"), re.M))
            for root in self.EDITIONS
        ]
        self.assertGreater(counts[0], 50)
        self.assertEqual(counts[0], counts[1])

    def test_both_editions_run_the_same_code(self):
        class Normalize(ast.NodeTransformer):
            """Ignore prose in strings and the repetition counts that size sample text."""

            def visit_JoinedStr(self, node):
                return ast.Constant("")

            def visit_Constant(self, node):
                return ast.Constant("") if isinstance(node.value, str) else node

            def visit_BinOp(self, node):
                self.generic_visit(node)
                text = isinstance(node.left, ast.Constant) and node.left.value == ""
                return node.left if text and isinstance(node.op, ast.Mult) else node

            def visit_Call(self, node):
                self.generic_visit(node)
                node.args = [a for a in node.args if getattr(a, "attr", "") != "IGNORECASE"]
                return node

        def shapes(page: Path) -> list[str]:
            blocks = re.findall(r"^```python\n(.*?)^```$", page.read_text(encoding="utf-8"), re.M | re.S)
            return [ast.dump(Normalize().visit(ast.parse(block))) for block in blocks]

        for page in self.pages(ROOT):
            with self.subTest(page=page.name):
                self.assertEqual(shapes(page), shapes(ROOT / "en" / page.relative_to(ROOT)))


if __name__ == "__main__":
    unittest.main()
