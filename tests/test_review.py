"""Review files: the parser, which attempt a review is about, and demo mode."""
from __future__ import annotations

import json
import shutil
import tempfile
import time
import unittest
from pathlib import Path

from helpers import RunningServer, make_root, quiet_app, server

ORDER = ["q1/p1", "q1/f1", "q2/p1"]

REVIEW = """# A session title

Intro line with `code` and **bold**.

## Part 1 · the query
**The question:** Count the users.
**Solution**
```sql
SELECT count(*) FROM users;
```
**Why it’s right**
It counts rows once.
**What you did:** close, one join too many
You joined twice.
More about it.

## Follow-up 1
<!-- part: q2/p1 -->
**The question:** Something else.
**Solution** A one-line solution.

## What to remember
- one
- two
"""


class Parser(unittest.TestCase):
    def test_sections_fields_and_markers(self):
        out = server.parse_review(REVIEW, ORDER)
        self.assertEqual(out["intro"], "Intro line with `code` and **bold**.")
        self.assertEqual(out["remember"], "- one\n- two")
        self.assertEqual(sorted(out["parts"]), ["q1/p1", "q2/p1"], "the marker sends the second section to q2/p1")
        first = out["parts"]["q1/p1"][0]
        self.assertEqual(first["heading"], "Part 1 · the query")
        self.assertEqual(first["question"], "Count the users.")
        self.assertEqual(first["solution"], "```sql\nSELECT count(*) FROM users;\n```")
        self.assertEqual(first["why"], "It counts rows once.", "a curly apostrophe in the label works")
        self.assertEqual(first["result"], "close, one join too many")
        self.assertEqual(first["did"], "You joined twice.\nMore about it.")
        second = out["parts"]["q2/p1"][0]
        self.assertEqual((second["solution"], second["did"]), ("A one-line solution.", ""))
        self.assertNotIn("<!--", json.dumps(out))

    def test_sections_fill_parts_in_session_order(self):
        text = "# t\n\n## a\n**Solution** 1\n## b\n**Solution** 2\n## c\n**Solution** 3\n"
        out = server.parse_review(text, ORDER)
        self.assertEqual([out["parts"][k][0]["solution"] for k in ORDER], ["1", "2", "3"])

    def test_two_sections_for_one_part(self):
        text = "# t\n## a\n<!-- part: q1/p1 -->\n**Solution** x\n## b\n<!-- part: q1/p1 -->\n**Solution** y\n## c\n**Solution** z\n"
        out = server.parse_review(text, ORDER)
        self.assertEqual([s["solution"] for s in out["parts"]["q1/p1"]], ["x", "y"])
        self.assertEqual(out["parts"]["q1/f1"][0]["solution"], "z", "an unmarked section takes the next part")

    def test_errors(self):
        with self.assertRaises(server.AppError) as e:
            server.parse_review("# t\n## a\n## b\n## c\n## d\n", ORDER)
        self.assertIn("more sections than the session has parts", str(e.exception))
        with self.assertRaises(server.AppError) as e:
            server.parse_review("# t\n## a\n<!-- part: q9/p9 -->\n", ORDER)
        self.assertIn("q9/p9", str(e.exception))

    def test_windows_line_endings_and_no_title(self):
        out = server.parse_review("Just an intro.\r\n\r\n## a\r\n**Solution** s\r\n", ORDER)
        self.assertEqual(out["intro"], "Just an intro.")
        self.assertEqual(out["parts"]["q1/p1"][0]["solution"], "s")


class ReviewFiles(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-review-"))
        self.root = make_root(self.tmp)
        self.user = self.tmp / "userdata"
        self.app = quiet_app(self.root, user_dir=self.user)
        session = self.app.read_session("experiments-cuped")
        self.parts = ["%s/%s" % (q["id"], p["id"]) for q in session["questions"] for p in q["parts"]]
        (self.user / "reviews").mkdir(parents=True)
        (self.user / "reviews" / "experiments-cuped.md").write_text("# CUPED\n\nIntro.\n\n## One\n**Solution** s1\n", encoding="utf-8")
        self.attempts = self.user / "attempts" / "experiments-cuped"
        self.attempts.mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def attempt(self, attempt_id, score=True):
        (self.attempts / (attempt_id + ".json")).write_text(json.dumps({"attemptId": attempt_id, "state": {"startedAt": 1, "finishedAt": 2}}))
        if score:
            (self.attempts / (attempt_id + ".score.md")).write_text("score", encoding="utf-8")

    def test_review_without_a_scored_attempt(self):
        self.attempt("20430101-090000", score=False)
        out = self.app.load_review("experiments-cuped")
        self.assertEqual(out["parts"][self.parts[0]][0]["solution"], "s1")
        self.assertNotIn("attempt", out)

    def test_newest_scored_attempt_is_the_one_reviewed(self):
        self.attempt("20430101-090000")
        self.attempt("20430102-090000")
        self.attempt("20430103-090000", score=False)
        out = self.app.load_review("experiments-cuped")
        self.assertEqual(out["attemptId"], "20430102-090000")

    def test_a_score_file_without_its_attempt_is_ignored(self):
        self.attempt("20430101-090000")
        (self.attempts / "20430105-090000.check.md").write_text("orphan", encoding="utf-8")
        self.assertEqual(self.app.load_review("experiments-cuped")["attemptId"], "20430101-090000")

    def test_no_review_yet_is_a_404(self):
        srv = RunningServer(self.app)
        try:
            status, _, body = srv.get("/api/review?session=experiments-bandits")
            self.assertEqual(status, 404)
            self.assertIn("no review yet", body["error"])
            status, _, body = srv.get("/api/review?session=experiments-cuped")
            self.assertEqual(status, 200)
            status, _, s = srv.get("/api/session?id=experiments-cuped")
            self.assertTrue(s["hasReview"])
        finally:
            srv.close()


class DemoMode(unittest.TestCase):
    """--demo reads demo/<id>.review.md and demo/<id>.attempt.json and never writes into demo/."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-demo-"))
        self.root = make_root(self.tmp)
        demo = self.root / "demo"
        demo.mkdir()
        (demo / "sql-basics.review.md").write_text("# SQL basics\n\nA sample review.\n\n## Drill 1\n**Solution** s\n", encoding="utf-8")
        state = {"startedAt": 1000, "finishedAt": 1000 + 20 * 60000, "current": 0, "q": {}, "selfReview": "sample"}
        (demo / "sql-basics.attempt.json").write_text(json.dumps({"session": "sql-basics", "attemptId": "20430103-193000", "state": state}))
        self.before = sorted((p.name, p.stat().st_mtime_ns) for p in demo.iterdir())
        self.scratch = self.tmp / "scratch"
        self.app = quiet_app(self.root, user_dir=self.scratch, demo=True)
        self.srv = RunningServer(self.app)

    def tearDown(self):
        self.srv.close()
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def test_demo_review_and_new_attempts(self):
        status, _, listing = self.srv.get("/api/sessions")
        item = next(x for x in listing if x["id"] == "sql-basics")
        self.assertEqual((item["review"], item["sample"], item["attempts"]), (True, True, 0))
        self.assertFalse(next(x for x in listing if x["id"] == "sql-funnels")["review"])
        status, _, review = self.srv.get("/api/review?session=sql-basics")
        self.assertEqual(status, 200)
        self.assertEqual(review["intro"], "A sample review.")
        self.assertEqual(review["attempt"]["state"]["selfReview"], "sample")
        self.assertEqual(review["attemptId"], "20430103-193000")
        status, _, s = self.srv.get("/api/session?id=sql-basics")
        self.assertTrue(s["demo"])
        self.assertIn("temporary", s["savedTo"])
        status, _, a = self.srv.post("/api/start", {"session": "sql-basics"})
        self.assertEqual(status, 200)
        self.srv.post("/api/save", {"session": "sql-basics", "attemptId": a["attemptId"], "state": {"startedAt": int(time.time() * 1000)}})
        self.assertTrue((self.scratch / "attempts" / "sql-basics" / (a["attemptId"] + ".json")).is_file())
        self.assertEqual(sorted((p.name, p.stat().st_mtime_ns) for p in (self.root / "demo").iterdir()), self.before, "demo/ is untouched")

    def test_a_demo_review_that_does_not_fit_its_session_is_reported(self):
        (self.root / "demo" / "sql-basics.review.md").write_text("# t\n" + "".join("## s%d\n" % i for i in range(20)), encoding="utf-8")
        status, _, body = self.srv.get("/api/review?session=sql-basics")
        self.assertEqual(status, 500)
        self.assertIn("more sections", body["error"])


class BundledDemo(unittest.TestCase):
    """Whatever ships in demo/ must load: every review parses against its session, every attempt has the right shape."""

    def test_every_bundled_demo_file_loads(self):
        demo = Path(server.__file__).parent / "demo"
        if not demo.is_dir():
            self.skipTest("no demo/ folder in this checkout")
        app = server.App(Path(server.__file__).parent, user_dir=tempfile.gettempdir(), demo=True)
        reviews = sorted(demo.glob("*.review.md"))
        for path in reviews:
            sid = path.name[: -len(".review.md")]
            with self.subTest(session=sid):
                out = app.load_review(sid)
                self.assertIn("attempt", out, "each sample review comes with its sample attempt")
                session = app.read_session(sid)
                qids = {q["id"] for q in session["questions"]}
                self.assertLessEqual(set(out["attempt"]["state"].get("q", {})), qids)
        for path in demo.iterdir():
            with self.subTest(file=path.name):
                self.assertRegex(path.name, r"^[a-z0-9-]+\.(review\.md|attempt\.json|runs\.jsonl|score\.md)$|^README\.md$")


if __name__ == "__main__":
    unittest.main()
