"""The answer keys and the sample reviews tell the truth.

Every ```sql and ```python block in grader_notes/ and in the demo reviews runs on freshly built data, and prints
exactly what the ```result block after it says. The sample attempt, its runs log and its score file agree with
the session they belong to and with each other.
"""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

from helpers import ROOT, built_data, server

FENCE = re.compile(r"^```([\w-]*)[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
COUNT_LINE = re.compile(r"^\((\d+) rows?\)$")
RUNNABLE = {"sql": "sql", "python": "python", "py": "python"}
NEEDS_LIBRARY = re.compile(r"No module named '(pandas|numpy|scipy)")


def answer_files():
    return sorted((ROOT / "grader_notes").glob("*.md")) + sorted((ROOT / "demo").glob("*.review.md"))


def session_for(path):
    sid = path.name.split(".")[0]
    return json.loads((ROOT / "sessions" / (sid + ".json")).read_text(encoding="utf-8"))


def runnable_blocks(text):
    """(language, code, line number, expected output or None) for every sql or python block."""
    blocks = [(m.group(1), m.group(2), text.count("\n", 0, m.start()) + 1, m.start(), m.end()) for m in FENCE.finditer(text)]
    for i, (lang, body, line, _, end) in enumerate(blocks):
        if lang not in RUNNABLE:
            continue
        expected = None
        if i + 1 < len(blocks):
            nlang, nbody, _, nstart, _ = blocks[i + 1]
            if nlang == "result" and not text[end:nstart].strip():
                expected = nbody
        yield RUNNABLE[lang], body, line, expected


def cell(v):
    return "NULL" if v is None else str(v)


def lines(text):
    return [line.rstrip() for line in text.rstrip("\n").split("\n")]


class AnswerFiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = built_data()

    def test_there_are_answer_keys_and_sample_reviews(self):
        self.assertGreaterEqual(len(list((ROOT / "grader_notes").glob("*.md"))), 4)
        self.assertGreaterEqual(len(list((ROOT / "demo").glob("*.review.md"))), 2)

    def test_every_file_names_a_session_and_has_runnable_blocks(self):
        for path in answer_files():
            with self.subTest(file=path.name):
                session = session_for(path)  # raises if the file name is not a session id
                self.assertEqual(session["id"], path.name.split(".")[0])
                self.assertTrue(list(runnable_blocks(path.read_text(encoding="utf-8"))), "no sql or python block to check")

    def test_fences_start_at_the_margin(self):
        # an indented fence would render as code but slip past the checks below
        for path in answer_files():
            with self.subTest(file=path.name):
                self.assertNotRegex(path.read_text(encoding="utf-8"), re.compile(r"^[ \t]+```", re.M))

    def test_every_block_prints_what_the_file_says(self):
        for path in answer_files():
            text = path.read_text(encoding="utf-8")
            session = session_for(path)
            folder = self.data / session["dataset"] if session.get("dataset") else None
            for lang, code, line, expected in runnable_blocks(text):
                with self.subTest(file=path.name, line=line):
                    self.assertIsNotNone(expected, "a ```result block must follow the %s block at line %d" % (lang, line))
                    if lang == "sql":
                        self.assertIsNotNone(folder, "SQL needs a session with a dataset")
                        self.check_sql(folder / "data.db", code, expected)
                    else:
                        self.check_python(folder / "files" if folder else None, code, expected)

    def check_sql(self, db, code, expected):
        res = server.run_sql(db, code)
        self.assertTrue(res["ok"], res.get("error"))
        want = lines(expected)
        count = COUNT_LINE.match(want[-1])
        listed = want[1:-1] if count else want[1:]
        self.assertEqual(want[0], " | ".join(res["columns"]))
        got = [" | ".join(cell(v) for v in row) for row in res["rows"][: len(listed)]]
        self.assertEqual(got, listed)
        self.assertEqual(res["rowCount"], int(count.group(1)) if count else len(listed))

    def check_python(self, files, code, expected):
        res = server.run_python(code, files, sys.executable, seconds=60)
        if not res["ok"] and NEEDS_LIBRARY.search(res.get("error", "")):
            self.skipTest("needs a practice library that is not installed: " + NEEDS_LIBRARY.search(res["error"]).group(1))
        self.assertTrue(res["ok"], res.get("error"))
        self.assertEqual(lines(res["stdout"]), lines(expected))


class SampleAttempts(unittest.TestCase):
    """demo/<id>.attempt.json, .runs.jsonl and .score.md describe a real, complete attempt at that session."""

    @classmethod
    def setUpClass(cls):
        cls.demo = ROOT / "demo"
        cls.data = built_data()
        cls.ids = sorted(p.name[: -len(".review.md")] for p in cls.demo.glob("*.review.md"))

    def load(self, sid):
        attempt = json.loads((self.demo / (sid + ".attempt.json")).read_text(encoding="utf-8"))
        session = json.loads((ROOT / "sessions" / (sid + ".json")).read_text(encoding="utf-8"))
        return attempt, session

    def test_each_review_comes_with_an_attempt_a_runs_log_and_a_score_file(self):
        self.assertTrue(self.ids)
        for sid in self.ids:
            for suffix in (".attempt.json", ".runs.jsonl", ".score.md"):
                self.assertTrue((self.demo / (sid + suffix)).is_file(), sid + suffix)

    def test_attempt_matches_its_session(self):
        for sid in self.ids:
            with self.subTest(session=sid):
                attempt, session = self.load(sid)
                self.assertEqual(attempt["session"], sid)
                self.assertRegex(attempt["attemptId"], server.ATTEMPT_ID)
                state = attempt["state"]
                self.assertLess(state["startedAt"], state["finishedAt"])
                questions = {q["id"]: q for q in session["questions"]}
                self.assertEqual(set(state["q"]), set(questions), "every question answered or at least seen")
                for qid, q in state["q"].items():
                    parts = {p["id"]: p for p in questions[qid]["parts"]}
                    self.assertEqual(set(q["parts"]), set(parts), qid)
                    self.assertEqual(q["revealed"], len(parts), "every part was shown")
                    for pid, p in q["parts"].items():
                        kind = parts[pid]["kind"]
                        text = p.get("answer", "") if kind == "text" else p.get("code", "")
                        self.assertTrue(text.strip(), "%s/%s is empty" % (qid, pid))

    def test_runs_log_matches_the_attempt_and_reruns_the_same(self):
        for sid in self.ids:
            attempt, session = self.load(sid)
            folder = self.data / session["dataset"] if session.get("dataset") else None
            entries = [json.loads(line) for line in (self.demo / (sid + ".runs.jsonl")).read_text(encoding="utf-8").splitlines() if line.strip()]
            counts = {}
            for n, e in enumerate(entries, 1):
                with self.subTest(session=sid, run=n):
                    counts[(e["question"], e["part"])] = counts.get((e["question"], e["part"]), 0) + 1
                    if e["lang"] == "sql":
                        res = server.run_sql(folder / "data.db", e["code"])
                        self.assertEqual(res["ok"], e["ok"])
                        if res["ok"]:
                            self.assertEqual((res["rowCount"], res["columns"], res["rows"][:25]), (e["rowCount"], e["columns"], e["firstRows"]))
                        else:
                            self.assertEqual(res["error"], e["error"])
                    else:
                        res = server.run_python(e["code"], folder / "files" if folder else None, sys.executable, seconds=60)
                        if not res["ok"] and NEEDS_LIBRARY.search(res.get("error", "")):
                            continue
                        self.assertEqual((res["ok"], res["stdout"]), (e["ok"], e["stdout"]))
            for qid, q in attempt["state"]["q"].items():
                for pid, p in q["parts"].items():
                    if "runs" in p:
                        self.assertEqual(p["runs"], counts.get((qid, pid), 0), "%s/%s run count" % (qid, pid))

    def test_the_last_run_of_each_part_is_the_code_it_was_left_with(self):
        for sid in self.ids:
            attempt, _ = self.load(sid)
            last = {}
            for line in (self.demo / (sid + ".runs.jsonl")).read_text(encoding="utf-8").splitlines():
                if line.strip():
                    e = json.loads(line)
                    last[(e["question"], e["part"])] = e["code"]
            for (qid, pid), code in last.items():
                with self.subTest(session=sid, part=qid + "/" + pid):
                    self.assertEqual(attempt["state"]["q"][qid]["parts"][pid]["code"], code)

    def test_score_file_arithmetic(self):
        row = re.compile(r"^\| `([\w-]+/[\w-]+)`[^|]*\| (\d+(?:\.\d+)?)% \| (\d+)% \|", re.M)
        for sid in self.ids:
            with self.subTest(session=sid):
                text = (self.demo / (sid + ".score.md")).read_text(encoding="utf-8")
                _, session = self.load(sid)
                rows = row.findall(text)
                keys = ["%s/%s" % (q["id"], p["id"]) for q in session["questions"] for p in q["parts"]]
                self.assertEqual([r[0] for r in rows], keys, "one row per part, in session order")
                weights = [float(r[1]) for r in rows]
                self.assertAlmostEqual(sum(weights), 100.0)
                total = sum(w * int(r[2]) for w, r in zip(weights, rows)) / 100
                stated = re.search(r"^\*\*Score: (\d+)/10\*\*", text, re.M)
                self.assertIsNotNone(stated, "the score line reads **Score: N/10**")
                self.assertEqual(int(stated.group(1)), int(total / 10 + 0.5), "weighted total %.2f%%" % total)
                self.assertIn("%.1f%%" % total, text, "the score file shows the weighted total")


if __name__ == "__main__":
    unittest.main()
