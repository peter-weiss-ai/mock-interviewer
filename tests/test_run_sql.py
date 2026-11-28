"""run_sql: what the SQL editor runs, what it refuses, and the helpers it adds to SQLite."""
from __future__ import annotations

import hashlib
import shutil
import sqlite3
import tempfile
import time
import unittest
from pathlib import Path

from helpers import built_data, server

RUNAWAY = "WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n) SELECT count(*) FROM n"


def make_db(path):
    con = sqlite3.connect(str(path))
    con.executescript("""
        CREATE TABLE t (id INTEGER, name TEXT, at TEXT, blob BLOB);
        INSERT INTO t VALUES (1, 'a;b', '2043-11-04 23:30:00', x'00ff'), (2, 'it''s', '2043-11-08', NULL), (3, NULL, '2043-02-28T10:00:00', NULL);
    """)
    con.commit()
    con.close()


def file_digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class RunSql(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-sql-"))
        self.db = self.tmp / "data.db"
        make_db(self.db)

    def tearDown(self):
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def run_ok(self, code):
        res = server.run_sql(self.db, code)
        self.assertTrue(res["ok"], res.get("error"))
        return res

    def refused(self, code):
        before = file_digest(self.db)
        res = server.run_sql(self.db, code)
        self.assertFalse(res["ok"], code)
        self.assertIn("read-only", res["error"], code)
        self.assertEqual(file_digest(self.db), before, "the database file is unchanged")
        return res

    def test_last_result_set_of_several_statements(self):
        res = self.run_ok("SELECT 1 AS first; SELECT id, name FROM t ORDER BY id")
        self.assertEqual(res["columns"], ["id", "name"])
        self.assertEqual(res["rows"], [[1, "a;b"], [2, "it's"], [3, None]])
        self.assertEqual(res["rowCount"], 3)
        self.assertFalse(res["more"])
        self.assertIsInstance(res["ms"], int)

    def test_semicolons_inside_strings_and_comments_do_not_split(self):
        res = self.run_ok("-- one; two\nSELECT 'x;y' AS v /* a; b */ ;\n-- trailing comment;")
        self.assertEqual(res["rows"], [["x;y"]])
        self.assertEqual(server.split_sql("select 1; select 2;select 3"), ["select 1;", "select 2;", "select 3"])
        self.assertEqual(server.split_sql("select 'a;b'; select \"c;d\""), ["select 'a;b';", 'select "c;d"'])

    def test_friendly_errors(self):
        self.assertEqual(server.run_sql(self.db, "   \n-- just a comment\n")["error"], "Nothing to run.")
        self.assertIn("no such table: nope", server.run_sql(self.db, "SELECT * FROM nope")["error"])
        self.assertIn("incomplete input", server.run_sql(self.db, "SELECT (1")["error"])
        self.assertIn("near \"SELEC\": syntax error", server.run_sql(self.db, "SELEC 1")["error"], "a typo is not called a write")
        res = server.run_sql(self.db, "SELECT 1 WHERE 0")
        self.assertTrue(res["ok"])
        self.assertEqual(res["rows"], [])

    def test_missing_database_says_how_to_build_it(self):
        res = server.run_sql(self.tmp / "nothing" / "data.db", "SELECT 1")
        self.assertFalse(res["ok"])
        self.assertIn("build_data.py", res["error"])

    def test_runaway_query_stops_after_five_seconds(self):
        self.assertEqual(server.SQL_SECONDS, 5)
        started = time.monotonic()
        res = server.run_sql(self.db, RUNAWAY)
        took = time.monotonic() - started
        self.assertFalse(res["ok"])
        self.assertIn("Stopped after 5 seconds", res["error"])
        self.assertGreaterEqual(took, 4.5)
        self.assertLess(took, 9)

    def test_writes_are_refused(self):
        for code in ("INSERT INTO t VALUES (9, 'x', '2043-01-01', NULL)", "UPDATE t SET name = 'x'", "DELETE FROM t",
                     "DROP TABLE t", "CREATE TABLE u (a)", "CREATE TEMP TABLE u (a)", "ALTER TABLE t ADD COLUMN c",
                     "REPLACE INTO t (id) VALUES (1)", "BEGIN", "SELECT 1; DELETE FROM t",
                     "WITH x AS (SELECT 1) INSERT INTO t (id) SELECT * FROM x",          # gets past the first-word check
                     "WITH x AS (SELECT 1) DELETE FROM t"):
            with self.subTest(code=code):
                self.refused(code)
        self.assertEqual(self.run_ok("SELECT count(*) FROM t")["rows"], [[3]])

    def test_attach_vacuum_and_pragma_writes_are_refused(self):
        target = self.tmp / "written.db"
        for code in ("ATTACH DATABASE '%s' AS x" % target, "ATTACH '%s' AS x; CREATE TABLE x.t (a)" % target,
                     "VACUUM INTO '%s'" % target, "VACUUM", "DETACH DATABASE main", "PRAGMA journal_mode = WAL",
                     "PRAGMA writable_schema = 1", "PRAGMA user_version = 7", "PRAGMA journal_mode"):
            with self.subTest(code=code):
                self.refused(code)
                self.assertFalse(target.exists(), "no file was created")

    def test_the_authorizer_alone_refuses_them_too(self):
        # the first-word check stops these before SQLite sees them; this checks the second line of defense by itself
        target = self.tmp / "written.db"
        con = server.open_db(self.db)
        try:
            for code in ("ATTACH '%s' AS x" % target, "VACUUM INTO '%s'" % target, "PRAGMA writable_schema = 1",
                         "PRAGMA journal_mode = WAL", "INSERT INTO t (id) VALUES (5)", "CREATE TEMP TABLE u (a)", "DETACH main"):
                with self.subTest(code=code):
                    with self.assertRaises(sqlite3.DatabaseError):
                        con.execute(code)
                    self.assertFalse(target.exists())
            self.assertEqual(con.execute("PRAGMA table_info(t)").fetchall()[0][1], "id", "read-only pragmas still work")
            self.assertEqual(con.execute("SELECT name FROM pragma_table_info('t') LIMIT 1").fetchall(), [("id",)])
        finally:
            con.close()

    def test_date_helpers(self):
        res = self.run_ok("""
            SELECT datediff('2043-11-08', '2043-11-01'), datediff('2043-11-08 01:00:00', '2043-11-07 23:59:59'),
                   date_trunc('week', '2043-11-08'), date_trunc('WEEK', '2043-11-02 08:00:00'), date_trunc('month', '2043-11-08'),
                   date_trunc('year', '2043-11-08'), date_trunc('day', '2043-02-28T10:00:00'),
                   date_trunc('quarter', '2043-11-08'), date_trunc('week', 'not a date'), datediff(NULL, '2043-01-01')""")
        self.assertEqual(res["rows"], [[7, 1, "2043-11-02", "2043-11-02", "2043-11-01", "2043-01-01", "2043-02-28", None, None, None]])
        self.assertEqual(self.run_ok("SELECT date_trunc('week', at) FROM t ORDER BY id")["rows"],
                         [["2043-11-02"], ["2043-11-02"], ["2043-02-23"]])

    def test_row_cap(self):
        res = self.run_ok("WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n LIMIT 6000) SELECT i FROM n")
        self.assertEqual(len(res["rows"]), server.MAX_ROWS)
        self.assertEqual(res["rows"][0], [1])
        self.assertEqual(res["rowCount"], server.COUNT_UP_TO)
        self.assertTrue(res["more"])
        res = self.run_ok("WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n LIMIT 300) SELECT i FROM n")
        self.assertEqual((len(res["rows"]), res["rowCount"], res["more"]), (server.MAX_ROWS, 300, False))

    def test_values_the_page_can_show(self):
        res = self.run_ok("SELECT blob, 9e999, -9e999, length(printf('%5000s', 'x')), printf('%5000s', 'x') FROM t WHERE id = 1")
        blob, inf, neg, n, long_text = res["rows"][0]
        self.assertEqual(blob, "00ff")
        self.assertEqual((inf, neg), ("inf", "-inf"))
        self.assertEqual(n, 5000)
        self.assertEqual(len(long_text), server.MAX_CELL_CHARS + 1)
        self.assertTrue(long_text.endswith("…"))

    def test_very_long_input_is_refused_quickly(self):
        res = server.run_sql(self.db, "SELECT '" + ";" * (server.MAX_SQL_CHARS + 1))
        self.assertFalse(res["ok"])
        self.assertIn("more SQL than", res["error"])

    def test_database_paths_with_awkward_characters(self):
        for name in ("has space", "hash#mark", "percent%20sign", "question?mark", "amp&ersand"):
            with self.subTest(folder=name):
                folder = self.tmp / name
                folder.mkdir()
                db = folder / "data.db"
                make_db(db)
                res = server.run_sql(db, "SELECT count(*) FROM t")
                self.assertTrue(res["ok"], res.get("error"))
                self.assertEqual(res["rows"], [[3]])


class RealData(unittest.TestCase):
    """A few queries against the built practice data, through the same function the editor uses."""

    def test_practice_tables_answer(self):
        data = built_data()
        res = server.run_sql(data / "workout-app" / "data.db", "SELECT count(*) FROM users; ")
        self.assertEqual(res["rows"], [[658]])
        res = server.run_sql(data / "grocery-app" / "data.db", 'SELECT count(*) FROM "orders.csv"')
        self.assertEqual(res["rows"], [[1745]])
        res = server.run_sql(data / "ride-hailing" / "data.db", "SELECT city FROM cities ORDER BY city")
        self.assertEqual([r[0] for r in res["rows"]], ["Austin", "Boston", "Phoenix", "Seattle"])


if __name__ == "__main__":
    unittest.main()
