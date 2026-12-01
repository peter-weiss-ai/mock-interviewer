"""Attempts: start, save, resume, pause, and the log of runs."""
from __future__ import annotations

import json
import os
import shutil
import stat
import tempfile
import time
import unittest
from pathlib import Path

from helpers import RunningServer, make_root, quiet_app, server

HOUR_MS = 3600 * 1000


class Attempts(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-attempts-"))
        self.root = make_root(self.tmp)
        self.app = quiet_app(self.root, user_dir=self.tmp / "userdata")
        self.folder = self.tmp / "userdata" / "attempts" / "sql-basics"

    def tearDown(self):
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def write_attempt(self, attempt_id, **state):
        self.folder.mkdir(parents=True, exist_ok=True)
        (self.folder / (attempt_id + ".json")).write_text(json.dumps({"session": "sql-basics", "attemptId": attempt_id, "state": state}))

    def test_start_save_and_open(self):
        a = self.app.start_attempt("sql-basics")
        self.assertRegex(a["attemptId"], r"^\d{8}-\d{6}$")
        self.assertEqual(a["session"], "sql-basics")
        self.assertLess(abs(a["state"]["startedAt"] - time.time() * 1000), 5000)
        state = dict(a["state"], current=0, q={"q1": {"spent": 12.5, "parts": {"p1": {"code": "select 1", "notes": "n"}}}})
        saved = self.app.save_attempt("sql-basics", a["attemptId"], state)
        self.assertTrue(saved["ok"])
        opened = self.app.open_attempt("sql-basics")
        self.assertEqual(opened["attemptId"], a["attemptId"])
        self.assertEqual(opened["state"], state)
        self.assertEqual(opened["savedAt"], saved["savedAt"])
        self.assertEqual([p.name for p in self.folder.iterdir()], [a["attemptId"] + ".json"], "no temporary files are left behind")

    @unittest.skipUnless(os.name == "posix", "file permissions are POSIX only")
    def test_answers_and_run_logs_are_readable_only_by_the_user(self):
        def mode(path):
            return stat.S_IMODE(os.stat(str(path)).st_mode)
        previous = os.umask(0o022)  # the usual default, under which a plain open() makes a file others can read
        self.addCleanup(os.umask, previous)
        data = self.tmp / "userdata"
        self.assertFalse(data.exists())
        a = self.app.start_attempt("sql-basics")
        res = self.app.run({"session": "sql-basics", "attemptId": a["attemptId"], "lang": "sql", "code": "SELECT 1"})
        self.assertTrue(res["ok"])
        self.app.save_attempt("sql-basics", a["attemptId"], dict(a["state"], current=0))
        log = self.folder / (a["attemptId"] + ".runs.jsonl")
        self.assertEqual({p.name: oct(mode(p)) for p in (data, data / "attempts", self.folder)},
                         {"userdata": "0o700", "attempts": "0o700", "sql-basics": "0o700"})
        self.assertEqual({p.suffix: oct(mode(p)) for p in (self.folder / (a["attemptId"] + ".json"), log)},
                         {".json": "0o600", ".jsonl": "0o600"})
        self.app.run({"session": "sql-basics", "attemptId": a["attemptId"], "lang": "sql", "code": "SELECT 2"})
        self.assertEqual(len(log.read_text(encoding="utf-8").splitlines()), 2, "later runs are added to the same log")
        self.assertEqual(oct(mode(log)), "0o600")

    @unittest.skipUnless(os.name == "posix", "file permissions are POSIX only")
    def test_a_data_folder_that_already_exists_keeps_its_permissions(self):
        data = self.tmp / "userdata"
        data.mkdir()
        os.chmod(str(data), 0o755)
        self.app.start_attempt("sql-basics")
        self.assertEqual(oct(stat.S_IMODE(os.stat(str(data)).st_mode)), "0o755", "only folders the server makes are 0700")
        self.assertEqual(oct(stat.S_IMODE(os.stat(str(self.folder)).st_mode)), "0o700")

    def test_save_needs_a_started_attempt_and_an_object(self):
        with self.assertRaises(server.AppError) as e:
            self.app.save_attempt("sql-basics", "20430101-000000", {})
        self.assertEqual(e.exception.status, 404)
        a = self.app.start_attempt("sql-basics")
        with self.assertRaises(server.AppError) as e:
            self.app.save_attempt("sql-basics", a["attemptId"], ["not", "an", "object"])
        self.assertEqual(e.exception.status, 400)
        with self.assertRaises(server.AppError):
            self.app.save_attempt("no-such-session", a["attemptId"], {})

    def test_two_starts_in_the_same_second_get_two_files(self):
        first = self.app.start_attempt("sql-basics")
        ids = [first["attemptId"]]
        while len(ids) < 3:
            a = self.app.start_attempt("sql-basics")
            if a["attemptId"].startswith(first["attemptId"]):
                ids.append(a["attemptId"])
            else:  # the clock ticked over: start again from this second
                first, ids = a, [a["attemptId"]]
        self.assertEqual(ids[1:], [ids[0] + "-2", ids[0] + "-3"])
        self.assertEqual(self.app.open_attempt("sql-basics")["attemptId"], ids[0] + "-3", "the newest is the one resumed")

    def test_resume_rules(self):
        now = time.time() * 1000
        self.write_attempt("20430101-090000", startedAt=now - 1 * HOUR_MS)
        self.assertEqual(self.app.open_attempt("sql-basics")["attemptId"], "20430101-090000", "running for an hour: resumable")
        self.write_attempt("20430101-090000", startedAt=now - 5 * HOUR_MS)
        self.assertIsNone(self.app.open_attempt("sql-basics"), "left running for 5 hours: not resumable")
        self.write_attempt("20430101-090000", startedAt=now - 50 * HOUR_MS, pausedAt=now - 49 * HOUR_MS, pausedMs=0)
        self.assertEqual(self.app.open_attempt("sql-basics")["attemptId"], "20430101-090000", "paused: resumable at any age")
        self.write_attempt("20430101-090000", startedAt=now - 1000, finishedAt=now)
        self.assertIsNone(self.app.open_attempt("sql-basics"), "finished: never resumed")

    def test_only_the_newest_attempt_is_considered(self):
        now = time.time() * 1000
        self.write_attempt("20430101-090000", startedAt=now - 1000)
        self.write_attempt("20430102-090000", startedAt=now - 1000, finishedAt=now)
        self.assertIsNone(self.app.open_attempt("sql-basics"))

    def test_unreadable_attempt_files_are_skipped(self):
        now = time.time() * 1000
        self.write_attempt("20430101-090000", startedAt=now - 1000)
        (self.folder / "20430102-090000.json").write_text("{broken")
        (self.folder / "20430103-090000.json").write_text("[1, 2]")
        self.assertEqual(self.app.open_attempt("sql-basics")["attemptId"], "20430101-090000")

    def test_pause_and_resume_keep_the_pause_record(self):
        a = self.app.start_attempt("sql-basics")
        paused = dict(a["state"], pausedAt=a["state"]["startedAt"] + 60000, pausedMs=0)
        self.app.save_attempt("sql-basics", a["attemptId"], paused)
        self.assertEqual(self.app.open_attempt("sql-basics")["state"]["pausedAt"], paused["pausedAt"])
        resumed = dict(a["state"], pausedMs=30000, pauses=[{"at": paused["pausedAt"], "until": paused["pausedAt"] + 30000}])
        self.app.save_attempt("sql-basics", a["attemptId"], resumed)
        state = self.app.open_attempt("sql-basics")["state"]
        self.assertNotIn("pausedAt", state)
        self.assertEqual(state["pauses"], resumed["pauses"])

    def test_a_late_save_from_the_same_page_does_not_overwrite_a_newer_one(self):
        a = self.app.start_attempt("sql-basics")
        aid, path = a["attemptId"], self.folder / (a["attemptId"] + ".json")
        paused = dict(a["state"], pausedAt=a["state"]["startedAt"] + 60000)
        self.assertTrue(self.app.save_attempt("sql-basics", aid, paused, "page-a", 2)["ok"])
        late = self.app.save_attempt("sql-basics", aid, dict(a["state"], current=0), "page-a", 1)
        self.assertEqual((late["ok"], late.get("stale")), (True, True))
        self.assertEqual(json.loads(path.read_text())["state"], paused, "the older state did not land on top")
        self.assertTrue(self.app.save_attempt("sql-basics", aid, paused, "page-a", 2).get("stale"), "same number: dropped too")
        reloaded = dict(paused, current=1)
        self.assertNotIn("stale", self.app.save_attempt("sql-basics", aid, reloaded, "page-b", 1), "a reloaded page starts over")
        self.assertEqual(json.loads(path.read_text())["state"], reloaded)
        unnumbered = dict(paused, current=2)
        self.assertNotIn("stale", self.app.save_attempt("sql-basics", aid, unnumbered))
        self.assertEqual(json.loads(path.read_text())["state"], unnumbered, "saves without numbers are always written")
        for page, seq in (("page-b", "3"), ("page-b", True), ("x" * 65, 9), (7, 9)):
            with self.subTest(page=page, seq=seq):
                self.assertNotIn("stale", self.app.save_attempt("sql-basics", aid, unnumbered, page, seq))

    def test_attempt_order(self):
        ids = ["20430101-090000-10", "20430101-090000", "20421231-235959", "20430101-090000-2"]
        self.assertEqual(sorted(ids, key=server.attempt_order),
                         ["20421231-235959", "20430101-090000", "20430101-090000-2", "20430101-090000-10"])


class OverHttp(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-http-"))
        self.root = make_root(self.tmp)
        self.app = quiet_app(self.root, user_dir=self.tmp / "userdata")
        self.srv = RunningServer(self.app)

    def tearDown(self):
        self.srv.close()
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def test_lifecycle_and_run_log(self):
        status, _, a = self.srv.post("/api/start", {"session": "sql-basics"})
        self.assertEqual(status, 200)
        aid = a["attemptId"]
        status, _, listing = self.srv.get("/api/sessions")
        self.assertEqual(next(x for x in listing if x["id"] == "sql-basics")["attempts"], 1)
        status, _, res = self.srv.post("/api/run", {"session": "sql-basics", "attemptId": aid, "question": "drills", "part": "p1",
                                                     "lang": "sql", "code": "SELECT count(*) AS n FROM users"})
        self.assertEqual((status, res["ok"], res["rows"]), (200, True, [[658]]))
        status, _, res = self.srv.post("/api/run", {"session": "sql-basics", "attemptId": aid, "lang": "sql", "code": "SELECT nope FROM users"})
        self.assertFalse(res["ok"])
        status, _, res = self.srv.post("/api/run", {"session": "sql-basics", "review": True, "lang": "sql", "code": "SELECT 1"})
        self.assertTrue(res["ok"])
        log = [json.loads(line) for line in (self.tmp / "userdata" / "attempts" / "sql-basics" / (aid + ".runs.jsonl")).read_text().splitlines()]
        self.assertEqual(len(log), 2, "the review-screen run is not logged against the attempt")
        self.assertEqual((log[0]["question"], log[0]["part"], log[0]["lang"], log[0]["ok"], log[0]["rowCount"]), ("drills", "p1", "sql", True, 1))
        self.assertEqual(log[0]["firstRows"], [[658]])
        self.assertIn("no such column", log[1]["error"])
        status, _, saved = self.srv.post("/api/save", {"session": "sql-basics", "attemptId": aid, "page": "p1", "seq": 2,
                                                       "state": {"startedAt": a["state"]["startedAt"], "current": 0}})
        self.assertEqual(status, 200)
        status, _, late = self.srv.post("/api/save", {"session": "sql-basics", "attemptId": aid, "page": "p1", "seq": 1,
                                                      "state": {"startedAt": a["state"]["startedAt"], "current": 9}})
        self.assertEqual((status, late.get("stale")), (200, True), "the page's save numbers reach save_attempt")
        status, _, opened = self.srv.get("/api/attempt?session=sql-basics")
        self.assertEqual(opened["attempt"]["attemptId"], aid)

    def test_run_needs_a_started_attempt(self):
        status, _, body = self.srv.post("/api/run", {"session": "sql-basics", "attemptId": "20430101-000000", "lang": "sql", "code": "SELECT 1"})
        self.assertEqual(status, 404)
        self.assertIn("start the session first", body["error"])

    def test_session_tells_the_page_where_answers_go(self):
        status, _, s = self.srv.get("/api/session?id=sql-basics")
        self.assertEqual(status, 200)
        self.assertTrue(s["savedTo"].endswith("attempts/sql-basics/"))
        self.assertEqual((s["editor"], s["demo"], s["hasReview"]), ("plain", False, False))
        self.assertEqual(s["questions"][0]["tables"][0]["preview"]["columns"][0], "user_id")
        self.assertEqual(len(s["questions"][0]["tables"][0]["preview"]["rows"]), 5)

    def test_default_data_folder_is_inside_the_repo_and_ignored_by_git(self):
        app = server.App(self.root)
        self.assertEqual(app.user_dir, self.root.resolve() / "userdata")
        ignored = (Path(server.__file__).parent / ".gitignore").read_text().split()
        self.assertIn("userdata/", ignored)
        self.assertIn("data/", ignored)


if __name__ == "__main__":
    unittest.main()
