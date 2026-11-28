"""The practice data: deterministic builds, the planted traps, and the build command."""
from __future__ import annotations

import contextlib
import csv
import io
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from helpers import build_data, built_data

# Row digests of every dataset (build_data.dataset_digest: rows and column types, not file bytes). The sessions quote
# numbers computed from these rows, so a change here means those numbers have to be checked again.
EXPECTED_DIGESTS = {
    "assistant-app": "2be33def2216f8820b6818cb92ed59b7fd7588738fec922f917e703df5b2361c",
    "kitchen-store": "916b0df816899e01e48d2335aa94efd896bcfd09ee0babafb647b9f7657ac3b2",
    "workout-app": "857bdec43ce6b3593a9bb95a67723297922c82c9d9fbbece2a35a290cba71a14",
    "workout-app-files": "8a4219aef23a1f4fc29cd09d4e899e675e79bfcb7f56a82056151c2aa9f72626",
    "grocery-app": "27922cadbcf92c1dd75d75e68c782ec8a28a6f0e674034afc23338a32873325e",
    "payments": "6c455d70c11db0ada581f645893feed70c741f8cc8576e3660f98a45d314fd80",
    "ride-hailing": "40afa9335ecd6a5fcf0ccef22756d627c50efbf6d14d266bcb34e1866d92fda1",
}


def query(db, sql):
    con = sqlite3.connect(str(db))
    try:
        return con.execute(sql).fetchall()
    finally:
        con.close()


def run_cli(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = build_data.main(list(args))
        except SystemExit as e:
            code = e.code
    return code, out.getvalue(), err.getvalue()


class Determinism(unittest.TestCase):
    def test_two_builds_give_the_same_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in build_data.DATASETS:
                with self.subTest(dataset=name):
                    build_data.build_dataset(name, Path(tmp))
                    first = build_data.dataset_contents(built_data() / name)
                    second = build_data.dataset_contents(Path(tmp) / name)
                    self.assertEqual(first, second)
                    self.assertTrue(first["tables"])

    def test_rows_match_the_recorded_digests(self):
        self.assertEqual(set(EXPECTED_DIGESTS), set(build_data.DATASETS))
        for name, digest in EXPECTED_DIGESTS.items():
            with self.subTest(dataset=name):
                self.assertEqual(build_data.dataset_digest(built_data() / name), digest)


class Contents(unittest.TestCase):
    def test_layout(self):
        data = built_data()
        for name in build_data.DATASETS:
            with self.subTest(dataset=name):
                self.assertTrue((data / name / "data.db").is_file())
        for name in ("grocery-app", "workout-app-files"):
            files = sorted(p.name for p in (data / name / "files").glob("*.csv"))
            tables = sorted(r[0] for r in query(data / name / "data.db", "SELECT name FROM sqlite_master WHERE type = 'table'"))
            self.assertEqual(files, tables, "each CSV file has a table of the same name for the screen's first rows")
        self.assertEqual([p.name for p in data.iterdir() if p.name.startswith(".")], [], "no half-built folders are left")

    def test_csv_files_hold_the_same_rows_as_their_tables(self):
        data = built_data()
        for name in ("grocery-app", "workout-app-files"):
            for path in sorted((data / name / "files").glob("*.csv")):
                with self.subTest(file=path.name):
                    with path.open(newline="", encoding="utf-8") as handle:
                        rows = list(csv.reader(handle))[1:]
                    table = query(data / name / "data.db", 'SELECT * FROM "%s" ORDER BY rowid' % path.name)
                    self.assertEqual(len(rows), len(table))
                    for got, want in zip(rows, table):
                        self.assertEqual(len(got), len(want))
                        for text, value in zip(got, want):
                            if value is None:
                                self.assertEqual(text, "")
                            elif isinstance(value, (int, float)):  # the CSV may write 74.10 where SQLite holds 74.1
                                self.assertEqual(float(text), value)
                            else:
                                self.assertEqual(text, value)

    def test_python_drill_files_match_the_sql_drill_tables(self):
        data = built_data()
        for table in ("users", "events"):
            sql = query(data / "workout-app" / "data.db", "SELECT * FROM %s ORDER BY rowid" % table)
            files = query(data / "workout-app-files" / "data.db", 'SELECT * FROM "%s.csv" ORDER BY rowid' % table)
            self.assertEqual(sql, files, table)

    def test_some_planted_traps(self):
        data = built_data()
        dupes = query(data / "assistant-app" / "data.db", "SELECT count(*) - count(DISTINCT session_id) FROM sessions")[0][0]
        self.assertEqual(dupes, 195, "duplicate session rows")
        never = query(data / "workout-app" / "data.db", "SELECT count(*) FROM users WHERE user_id NOT IN (SELECT user_id FROM events)")[0][0]
        self.assertEqual(never, 61, "users with no events")
        null_cats = query(data / "kitchen-store" / "data.db", "SELECT count(*) FROM products WHERE category IS NULL")[0][0]
        self.assertEqual(null_cats, 4, "products with no category")
        two_fleets = query(data / "ride-hailing" / "data.db", "SELECT driver_id FROM driver_fleets GROUP BY driver_id HAVING count(*) = 2")
        self.assertLessEqual({1023, 1222}, {r[0] for r in two_fleets}, "the two drivers planted in two fleets")
        domains = query(data / "kitchen-store" / "data.db", "SELECT DISTINCT substr(email, instr(email, '@') + 1) FROM profile_updates ORDER BY 1")
        self.assertEqual([r[0] for r in domains], ["example.com", "example.net", "example.org"], "only reserved example domains")


class Command(unittest.TestCase):
    def test_build_check_and_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, out, _ = run_cli("--out", tmp, "--only", "payments", "ride-hailing")
            self.assertEqual(code, 0)
            self.assertIn("Built 2 datasets", out)
            code, out, _ = run_cli("--out", tmp, "--check", "--only", "payments", "ride-hailing")
            self.assertEqual(code, 0, out)
            self.assertEqual(out.count("matches a fresh build"), 2)
            con = sqlite3.connect(str(Path(tmp) / "payments" / "data.db"))
            con.execute("UPDATE transactions SET amount = amount + 1 WHERE rowid = 1")
            con.commit()
            con.close()
            code, out, _ = run_cli("--out", tmp, "--check", "--only", "payments")
            self.assertEqual(code, 1)
            self.assertIn("DIFFERS", out)
            code, out, _ = run_cli("--out", tmp, "--check", "--only", "grocery-app")
            self.assertEqual(code, 1)
            self.assertIn("missing", out)

    def test_rebuild_replaces_a_dataset_whole(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_cli("--out", tmp, "--only", "grocery-app")
            stray = Path(tmp) / "grocery-app" / "files" / "stray.csv"
            stray.write_text("x\n")
            run_cli("--out", tmp, "--only", "grocery-app")
            self.assertFalse(stray.exists())
            self.assertEqual(build_data.dataset_digest(Path(tmp) / "grocery-app"), EXPECTED_DIGESTS["grocery-app"])

    def test_a_folder_it_did_not_build_is_left_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            mine = Path(tmp) / "payments"
            (mine / "sub").mkdir(parents=True)
            (mine / "keep.txt").write_text("mine\n")
            (mine / "sub" / "y").write_text("mine too\n")
            code, out, err = run_cli("--out", tmp, "--only", "payments")
            self.assertEqual(code, 1)
            self.assertIn("was not built by build_data.py", err)
            self.assertEqual(sorted(p.relative_to(mine).as_posix() for p in mine.rglob("*")), ["keep.txt", "sub", "sub/y"])
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["payments"], "no half-built folder is left")
            (Path(tmp) / "kitchen-store").write_text("a file, not a folder\n")
            code, _, err = run_cli("--out", tmp, "--only", "kitchen-store")
            self.assertEqual(code, 1)
            self.assertEqual((Path(tmp) / "kitchen-store").read_text(), "a file, not a folder\n")

    def test_an_empty_folder_is_used_and_every_build_is_marked(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "payments").mkdir()
            code, _, err = run_cli("--out", tmp, "--only", "payments")
            self.assertEqual(code, 0, err)
            self.assertTrue((Path(tmp) / "payments" / build_data.MARKER).is_file())
            self.assertEqual(build_data.dataset_digest(Path(tmp) / "payments"), EXPECTED_DIGESTS["payments"])
        for name in build_data.DATASETS:
            with self.subTest(dataset=name):
                self.assertTrue((built_data() / name / build_data.MARKER).is_file())

    def test_the_home_folder_and_folders_above_it_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "home" / "someone"
            home.mkdir(parents=True)
            with mock.patch.object(Path, "home", return_value=home):
                for out in (home, home.parent, Path(tmp)):
                    with self.subTest(out=out):
                        code, _, err = run_cli("--out", str(out), "--only", "payments")
                        self.assertEqual(code, 2)
                        self.assertIn("home folder", err)
                code, _, err = run_cli("--out", str(home / "data"), "--only", "payments")
                self.assertEqual(code, 0, err)
            self.assertEqual(sorted(p.name for p in home.iterdir()), ["data"], "nothing was written above data/")

    def test_list_and_bad_names(self):
        code, out, _ = run_cli("--list")
        self.assertEqual(code, 0)
        for name in build_data.DATASETS:
            self.assertIn(name, out)
        self.assertIn("sql-basics", out)
        code, _, err = run_cli("--only", "no-such-dataset")
        self.assertEqual(code, 2)
        self.assertIn("unknown dataset", err)

    def test_an_unwritable_output_folder_is_a_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            blocker = Path(tmp) / "file"
            blocker.write_text("not a folder")
            code, _, err = run_cli("--out", str(blocker), "--only", "payments")
            self.assertEqual(code, 1)
            self.assertIn("Could not write", err)


if __name__ == "__main__":
    unittest.main()
