"""Every session file has the shape the page relies on, and what it says about itself is true."""
from __future__ import annotations

import json
import re
import sqlite3
import unittest

from helpers import ROOT, build_data, built_data, server

SESSION_KEYS = {"id", "title", "summary", "minutes", "scoreSay", "dataset", "runHint", "rules", "questions"}
REQUIRED_SESSION = {"id", "title", "summary", "minutes", "scoreSay", "rules", "questions"}
QUESTION_KEYS = {"id", "label", "minutes", "context", "parts", "tables", "tablesTitle", "dialect", "dialectTitle", "dialectOpen", "unscored"}
REQUIRED_QUESTION = {"id", "label", "minutes", "parts"}
PART_KEYS = {"id", "label", "kind", "prompt", "items", "itemsLabel", "table"}
REQUIRED_PART = {"id", "label", "kind", "prompt"}
TRACKS = ("sql-", "python-", "stats-", "experiments-", "case-", "evals-", "ai-", "behavioral-", "mock-")


def load_all():
    out = {}
    for path in sorted((ROOT / "sessions").glob("*.json")):
        out[path.stem] = json.loads(path.read_text(encoding="utf-8"))
    return out


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


class SessionFiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sessions = load_all()

    def each(self):
        for stem, s in self.sessions.items():
            with self.subTest(session=stem):
                yield stem, s

    def test_there_are_sessions(self):
        self.assertGreaterEqual(len(self.sessions), 45)

    def test_id_is_the_file_name_and_a_safe_topic_slug(self):
        for stem, s in self.each():
            self.assertEqual(s.get("id"), stem)
            self.assertRegex(stem, server.SAFE_ID)
            self.assertTrue(stem.startswith(TRACKS), "the id starts with a track prefix")
            self.assertNotRegex(stem, r"wk\d|week|day\d")

    def test_keys_and_types(self):
        for stem, s in self.each():
            self.assertLessEqual(REQUIRED_SESSION, set(s))
            self.assertLessEqual(set(s), SESSION_KEYS, "unknown keys: %s" % (set(s) - SESSION_KEYS))
            self.assertIsInstance(s["title"], str)
            self.assertTrue(is_number(s["minutes"]) and s["minutes"] > 0)
            self.assertTrue(s["rules"] and all(isinstance(r, str) and r.strip() for r in s["rules"]))
            self.assertTrue(s["questions"])
            for q in s["questions"]:
                self.assertLessEqual(REQUIRED_QUESTION, set(q))
                self.assertLessEqual(set(q), QUESTION_KEYS, "unknown keys in %s: %s" % (q.get("id"), set(q) - QUESTION_KEYS))
                self.assertTrue(is_number(q["minutes"]) and q["minutes"] > 0)
                self.assertTrue(q["parts"])
                for p in q["parts"]:
                    self.assertLessEqual(REQUIRED_PART, set(p))
                    self.assertLessEqual(set(p), PART_KEYS, "unknown keys in %s/%s" % (q["id"], p.get("id")))
                    self.assertIn(p["kind"], server.KINDS)
                    self.assertTrue(isinstance(p["prompt"], str) and p["prompt"].strip())
                    if "items" in p:
                        self.assertTrue(isinstance(p["items"], int) and p["items"] >= 1)
                    if "table" in p:
                        self.assertTrue(all(len(row) == len(p["table"]["columns"]) for row in p["table"]["rows"]))

    def test_the_server_accepts_every_file(self):
        app = server.App(ROOT)
        for stem, _ in self.each():
            app.read_session(stem)  # raises AppError on a shape the page can't use

    def test_question_and_part_ids_are_unique(self):
        for stem, s in self.each():
            qids = [q["id"] for q in s["questions"]]
            self.assertEqual(len(qids), len(set(qids)))
            for q in s["questions"]:
                pids = [p["id"] for p in q["parts"]]
                self.assertEqual(len(pids), len(set(pids)), q["id"])
                for pid in pids:
                    self.assertRegex(pid, r"^[\w-]+$")  # review files name parts as <question id>/<part id>
                self.assertRegex(q["id"], r"^[\w-]+$")

    def test_titles_are_unique_and_carry_no_schedule(self):
        titles = [s["title"] for s in self.sessions.values()]
        self.assertEqual(len(titles), len(set(titles)))
        for stem, s in self.each():
            self.assertNotRegex(s["title"], r"(?i)\bweek \d|\bday \d|if asked")

    def test_question_times_fit_in_the_session(self):
        for stem, s in self.each():
            self.assertLessEqual(sum(q["minutes"] for q in s["questions"]), s["minutes"])

    def test_first_rule_states_the_real_minutes_questions_and_parts(self):
        for stem, s in self.each():
            m = re.match(r"^\*\*(\d+) minutes(?:, (\d+) (?:questions?|cases?), (\d+) parts)?\.\*\*", s["rules"][0])
            self.assertIsNotNone(m, "the first rule starts with **N minutes[, Q questions, P parts].**")
            self.assertEqual(int(m.group(1)), s["minutes"])
            if m.group(2):
                self.assertEqual(int(m.group(2)), len(s["questions"]))
                self.assertEqual(int(m.group(3)), sum(len(q["parts"]) for q in s["questions"]))

    def test_summary_counts_match(self):
        for stem, s in self.each():
            summary = s["summary"]
            counts = [len(q["parts"]) for q in s["questions"]]
            m = re.match(r"^(\d+) (?:questions?|cases?)\b", summary)
            if m:
                self.assertEqual(int(m.group(1)), len(s["questions"]))
            m = re.match(r"^\d+ (?:questions?|cases?), (\d+) parts\b", summary)
            if m:
                self.assertEqual(int(m.group(1)), sum(counts))
            for total in re.findall(r"\b(\d+) parts in all\b", summary):
                self.assertEqual(int(total), sum(counts))
            # "(4 parts)" after each question it describes: the numbers must be the part counts of consecutive questions
            per_question = [int(n) for n in re.findall(r"\((\d+) parts\b", summary)]
            if per_question:
                runs = [counts[i:i + len(per_question)] for i in range(len(counts) - len(per_question) + 1)]
                self.assertIn(per_question, runs)

    def test_follow_up_counts_in_the_rules_match(self):
        for stem, s in self.each():
            for rule in s["rules"]:
                m = re.search(r"\bhas (\d+) follow-ups\b", rule)
                if m:
                    for q in s["questions"]:
                        self.assertEqual(len(q["parts"]), int(m.group(1)) + 1, q["id"])

    def test_score_phrase_names_the_session(self):
        for stem, s in self.each():
            unscored = all(q.get("unscored") for q in s["questions"])
            self.assertEqual(s["scoreSay"], ("check " if unscored else "score ") + stem)

    def test_run_hint_only_where_there_is_code(self):
        for stem, s in self.each():
            has_code = any(p["kind"] in server.RUNNABLE for q in s["questions"] for p in q["parts"])
            if "runHint" in s:
                self.assertTrue(has_code, "runHint is never shown on a session with no code part")


class SessionData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sessions = load_all()
        cls.data = built_data()

    def test_dataset_is_known_and_needed(self):
        for stem, s in self.sessions.items():
            with self.subTest(session=stem):
                kinds = {p["kind"] for q in s["questions"] for p in q["parts"]}
                lists_tables = any(q.get("tables") for q in s["questions"])
                if "dataset" in s:
                    self.assertIn(s["dataset"], build_data.DATASETS)
                if "sql" in kinds or lists_tables:
                    self.assertIn("dataset", s, "SQL parts and table lists need a dataset")

    def test_every_dataset_is_used(self):
        used = {s.get("dataset") for s in self.sessions.values()}
        self.assertEqual(set(build_data.DATASETS) - used, set())

    def test_listed_tables_exist_with_the_listed_columns(self):
        for stem, s in self.sessions.items():
            for q in s["questions"]:
                for t in q.get("tables") or []:
                    with self.subTest(session=stem, table=t["name"]):
                        folder = self.data / s["dataset"]
                        con = sqlite3.connect(str(folder / "data.db"))
                        try:
                            columns = [r[1] for r in con.execute('PRAGMA table_info("%s")' % t["name"].replace('"', '""'))]
                        finally:
                            con.close()
                        self.assertTrue(columns, "table %s is not in data/%s/data.db" % (t["name"], s["dataset"]))
                        self.assertEqual([c[0] for c in t["columns"]], columns)
                        if t["name"].endswith(".csv"):
                            self.assertTrue((folder / "files" / t["name"]).is_file(), "Python parts read files/%s" % t["name"])

    def test_csv_files_named_in_prompts_exist(self):
        for stem, s in self.sessions.items():
            if "dataset" not in s:
                continue
            text = json.dumps(s)
            files = self.data / s["dataset"] / "files"
            names = set(re.findall(r"read_csv\(\\\"([\w.-]+\.csv)\\\"", text)) - {"file.csv"}  # file.csv: the reminders' placeholder
            for name in sorted(names):
                with self.subTest(session=stem, file=name):
                    self.assertTrue((files / name).is_file())


if __name__ == "__main__":
    unittest.main()
