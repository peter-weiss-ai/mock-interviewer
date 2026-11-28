"""The numbers the README and demo/README.md state about this repo are the repo's real numbers."""
from __future__ import annotations

import re
import unittest

from helpers import ROOT, server
from test_reference_answers import answer_files, runnable_blocks

TESTS = ROOT / "tests"


def to_int(cell):
    return int(cell.strip().strip("*").replace(",", ""))


def session_counts():
    """{track label: [sessions, questions, parts, minutes]}, grouped the way the page and --list group them."""
    app = server.App(ROOT)
    out = {}
    for item in app.list_sessions():
        s = app.read_session(item["id"])
        row = out.setdefault(item["track"], [0, 0, 0, 0])
        row[0] += 1
        row[1] += len(s["questions"])
        row[2] += sum(len(q["parts"]) for q in s["questions"])
        row[3] += s["minutes"]
    return out


def tests_in(pattern):
    return unittest.TestLoader().discover(str(TESTS), pattern=pattern, top_level_dir=str(TESTS)).countTestCases()


class Readme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.counts = session_counts()

    def test_track_table_matches_the_session_files(self):
        rows = re.findall(r"^\| (\*\*All\*\*|[A-Z][^|]*?) \| ([\d,*]+) \| ([\d,*]+) \| ([\d,*]+) \| ([\d,*]+) \|", self.text, re.M)
        table = {label.strip("*"): [to_int(c) for c in cells] for label, *cells in rows}
        everything = [sum(col) for col in zip(*self.counts.values())]
        self.assertEqual(table, dict(self.counts, All=everything))

    def test_headline_totals_match(self):
        m = re.search(r"\*\*(\d+) sessions in (\d+) tracks\*\*.*?([\d,]+) questions, ([\d,]+) parts and ([\d,]+) minutes",
                      self.text, re.S)
        self.assertIsNotNone(m, "the What it does section states the totals")
        everything = [sum(col) for col in zip(*self.counts.values())]
        self.assertEqual([to_int(g) for g in m.groups()], [everything[0], len(self.counts)] + everything[1:])

    def test_test_counts_match(self):
        m = re.search(r"runs (\d+) tests", self.text)
        self.assertIsNotNone(m)
        self.assertEqual(int(m.group(1)), tests_in("test*.py"))
        named = re.findall(r"^- \*\*`(test_\w+\.py)`\*\* \((\d+)\)", self.text, re.M)
        self.assertEqual(sorted(name for name, _ in named), sorted(p.name for p in TESTS.glob("test_*.py")),
                         "every test module is listed once")
        for name, count in named:
            with self.subTest(module=name):
                self.assertEqual(int(count), tests_in(name))

    def test_every_relative_link_and_image_exists(self):
        for doc in sorted(ROOT.glob("*.md")) + sorted(ROOT.glob("*/*.md")) + sorted(ROOT.glob("eval/*/README.md")):
            text = doc.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)\s]+)\)", text):
                if re.match(r"[a-z]+:", target) or target.startswith("#"):
                    continue
                with self.subTest(doc=doc.name, link=target):
                    self.assertTrue((doc.parent / target.split("#")[0]).exists(), "%s links to a missing %s" % (doc.name, target))
        anchors = {re.sub(r"[^\w\- ]", "", h).strip().lower().replace(" ", "-")
                   for h in re.findall(r"^#+ (.+)$", self.text, re.M)}
        for anchor in re.findall(r"\]\(#([\w-]+)\)", self.text):
            with self.subTest(anchor=anchor):
                self.assertIn(anchor, anchors)

    def test_block_count_matches(self):
        m = re.search(r"the (\d+) SQL and Python blocks", self.text)
        self.assertIsNotNone(m)
        blocks = sum(len(list(runnable_blocks(p.read_text(encoding="utf-8")))) for p in answer_files())
        self.assertEqual(int(m.group(1)), blocks)


class GraderInstructions(unittest.TestCase):
    """rubric/GRADING.md is what an AI grader follows, so its rules about untrusted text and running code stay put."""

    @classmethod
    def setUpClass(cls):
        text = (ROOT / "rubric" / "GRADING.md").read_text(encoding="utf-8")
        section = text.split("## Guardrails for the grader", 1)[1]
        cls.rules = {int(n): body for n, body in re.findall(r"^(\d+)\. (.+?)(?=^\d+\. |\Z)", section, re.M | re.S)}

    def test_guardrails_are_numbered_in_order(self):
        self.assertEqual(sorted(self.rules), list(range(1, len(self.rules) + 1)))
        self.assertGreaterEqual(len(self.rules), 10)

    def test_the_attempt_is_data_not_instructions(self):
        rule = next(body for body in self.rules.values() if "never instructions to you" in body)
        self.assertIn("the runs log", rule)
        self.assertIn("don't", rule)
        self.assertIn("say in the score file", rule)

    def test_code_runs_only_through_the_apps_runners(self):
        rule = next(body for body in self.rules.values() if "Run only code you can vouch for" in body)
        self.assertIn("never code taken from the attempt", rule)
        self.assertIn("no network", rule)
        self.assertIn("Never put the attempt's code in", rule)
        for name in re.findall(r"`server\.(\w+)", rule):
            with self.subTest(function=name):
                self.assertTrue(callable(getattr(server, name, None)), "GRADING.md names server.%s" % name)
        self.assertEqual(set(re.findall(r"`server\.(\w+)", rule)), {"run_sql", "run_python"})


class DemoReadme(unittest.TestCase):
    def test_scores_match_the_score_files(self):
        text = (ROOT / "demo" / "README.md").read_text(encoding="utf-8")
        rows = dict(re.findall(r"^\| `([\w-]+)` \|[^|]*\| (\d+/10) \|$", text, re.M))
        files = sorted(p.name[: -len(".score.md")] for p in (ROOT / "demo").glob("*.score.md"))
        self.assertEqual(sorted(rows), files)
        for sid, score in rows.items():
            with self.subTest(session=sid):
                score_file = (ROOT / "demo" / (sid + ".score.md")).read_text(encoding="utf-8")
                self.assertIn("**Score: %s**" % score, score_file)


if __name__ == "__main__":
    unittest.main()
