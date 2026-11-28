"""run_python: output, errors, the time limit, the output cap and the copy of the practice files."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import site
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from helpers import built_data, server

HAS_PANDAS = importlib.util.find_spec("pandas") is not None


def gone(pid, wait=5.0):
    """True once no process has this id (a killed process can take a moment to be reaped)."""
    deadline = time.monotonic() + wait
    while time.monotonic() < deadline:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return True
        except PermissionError:
            return False
        time.sleep(0.05)
    return False


def wait_for_json(path, wait=20.0):
    """The JSON a script wrote to `path` (through a rename, so it is never half written), once it is there."""
    deadline = time.monotonic() + wait
    while time.monotonic() < deadline:
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        time.sleep(0.05)
    raise AssertionError("the script did not write %s" % path.name)


def report_and_wait(path):
    """A script that writes its process id and working folder to `path`, then sleeps for a minute."""
    return ("import json, os, time\n"
            "with open(%r, 'w') as f:\n"
            "    json.dump({'pid': os.getpid(), 'cwd': os.getcwd()}, f)\n"
            "os.replace(%r, %r)\n"
            "time.sleep(60)\n") % (str(path) + ".part", str(path) + ".part", str(path))


def snapshot(folder):
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(folder).iterdir())}


class RunPython(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-py-"))

    def tearDown(self):
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def run_code(self, code, files=None, seconds=server.PY_SECONDS):
        return server.run_python(code, files, sys.executable, seconds=seconds)

    def test_stdout(self):
        res = self.run_code("print('hello', 6 * 7)\nprint('é ✓')")
        self.assertTrue(res["ok"])
        self.assertEqual(res["stdout"], "hello 42\né ✓\n")
        self.assertNotIn("error", res)

    def test_error_names_answer_py_not_the_temporary_path(self):
        res = self.run_code("x = 1\nraise ValueError('bad value')")
        self.assertFalse(res["ok"])
        self.assertIn('File "answer.py", line 2', res["error"])
        self.assertIn("ValueError: bad value", res["error"])
        self.assertNotIn("mock-interviewer-run-", res["error"])
        self.assertNotIn(tempfile.gettempdir(), res["error"])

    def test_exit_status_without_stderr(self):
        res = self.run_code("import sys\nprint('partial')\nsys.exit(3)")
        self.assertFalse(res["ok"])
        self.assertEqual(res["stdout"], "partial\n")
        self.assertIn("status 3", res["error"])

    def test_missing_library_hint(self):
        res = self.run_code("import pandas_that_does_not_exist")
        self.assertFalse(res["ok"])
        self.assertIn("ModuleNotFoundError", res["error"])
        res = self.run_code("raise ModuleNotFoundError(\"No module named 'pandas'\")")
        self.assertIn("pip install -r requirements.txt", res["error"])

    def test_a_python_that_cannot_start(self):
        res = server.run_python("print(1)", None, str(self.tmp / "no-such-python"))
        self.assertFalse(res["ok"])
        self.assertIn("Could not start Python", res["error"])

    def test_timeout_stops_the_script_and_its_children(self):
        self.assertEqual(server.PY_SECONDS, 30)
        pid_file = self.tmp / "child.pid"
        code = ("import subprocess, sys, time\n"
                "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
                "open(%r, 'w').write(str(child.pid))\n"
                "print('started', flush=True)\n"
                "time.sleep(60)\n") % str(pid_file)
        started = time.monotonic()
        res = self.run_code(code, seconds=2)
        took = time.monotonic() - started
        self.assertFalse(res["ok"])
        self.assertIn("Stopped after 2 seconds", res["error"])
        self.assertEqual(res["stdout"], "started\n", "output printed before the stop is kept")
        self.assertLess(took, 10, "the child holding the output pipe open does not keep the call waiting")
        if os.name == "posix":
            self.assertTrue(gone(int(pid_file.read_text())), "the child process was killed too")

    def test_background_children_do_not_outlive_a_normal_exit(self):
        if os.name != "posix":
            self.skipTest("process groups are POSIX only")
        pid_file = self.tmp / "child.pid"
        code = ("import subprocess, sys\n"
                "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n"
                "open(%r, 'w').write(str(child.pid))\n") % str(pid_file)
        res = self.run_code(code)
        self.assertTrue(res["ok"], res.get("error"))
        self.assertTrue(gone(int(pid_file.read_text())))

    def test_practice_files_are_a_copy(self):
        files = self.tmp / "files"
        files.mkdir()
        (files / "a.csv").write_text("x\n1\n", encoding="utf-8")
        (files / "b.csv").write_text("y\n2\n", encoding="utf-8")
        before = snapshot(files)
        code = ("import os\n"
                "print(sorted(os.listdir('.')))\n"
                "open('a.csv', 'w').write('overwritten')\n"
                "os.remove('b.csv')\n"
                "open('c.csv', 'w').write('new')\n"
                "print(sorted(os.listdir('.')))\n")
        res = self.run_code(code, files)
        self.assertTrue(res["ok"], res.get("error"))
        self.assertEqual(res["stdout"], "['a.csv', 'b.csv']\n['a.csv', 'c.csv']\n")
        self.assertEqual(snapshot(files), before, "the practice files are unchanged")
        res = self.run_code("import os\nprint(sorted(os.listdir('.')))", files)
        self.assertEqual(res["stdout"], "['a.csv', 'b.csv']\n", "the next run starts from a fresh copy")

    def test_no_files_folder_means_an_empty_working_folder(self):
        res = self.run_code("import os\nprint(os.listdir('.'))", self.tmp / "missing")
        self.assertEqual(res["stdout"], "[]\n")

    def test_temporary_folder_is_removed(self):
        res = self.run_code("import os\nprint(os.path.dirname(os.getcwd()))")
        self.assertFalse(os.path.exists(res["stdout"].strip()))

    def test_the_script_gets_a_short_environment_with_no_secrets(self):
        secret_names = ("MOCK_TEST_API_KEY", "AWS_SECRET_ACCESS_KEY", "GITHUB_TOKEN", "SSH_AUTH_SOCK")
        planted = dict.fromkeys(secret_names, "planted-test-value")  # stand-ins, not real credentials
        planted["LANG"] = "en_US.UTF-8"
        code = ("import json, os, site\n"
                "print(json.dumps({'env': dict(os.environ), 'cwd': os.getcwd(), 'user_site': site.getusersitepackages()}))\n")
        with mock.patch.dict(os.environ, planted):
            res = self.run_code(code)
        self.assertTrue(res["ok"], res.get("error"))
        seen = json.loads(res["stdout"])
        env = seen["env"]
        for name in secret_names:
            self.assertNotIn(name, env)
        self.assertNotIn("planted", res["stdout"], "no planted value reached the script")
        self.assertEqual(env["LANG"], "en_US.UTF-8", "the locale is kept")
        self.assertEqual(env["PATH"], os.environ.get("PATH", os.defpath))
        run_folder = os.path.dirname(seen["cwd"])
        self.assertEqual(os.path.realpath(env["HOME"]), os.path.join(os.path.realpath(run_folder), "home"),
                         "HOME is a folder of the run's own")
        self.assertFalse(os.path.exists(run_folder), "and it is removed with the run")
        self.assertEqual(seen["user_site"], site.getusersitepackages(), "libraries installed with pip --user still import")
        allowed = set(server.RUN_ENV_KEPT) | {"HOME", "USERPROFILE", "PYTHONIOENCODING", "PYTHONDONTWRITEBYTECODE",
                                              "PYTHONUSERBASE", "LC_CTYPE", "__CF_USER_TEXT_ENCODING"}
        self.assertEqual(set(env) - allowed, set(), "only the listed names (and ones the OS or Python add) are there")

    def test_output_is_capped_while_streaming(self):
        code = "import sys\nchunk = 'x' * 999 + '\\n'\nfor _ in range(50000):\n    sys.stdout.write(chunk)\nprint('END')\n"
        res = self.run_code(code)
        self.assertTrue(res["ok"], res.get("error"))
        self.assertTrue(res["truncated"])
        self.assertTrue(res["stdout"].startswith("[output cut: showing the last 20,000 of 50,000,004 bytes]"))
        self.assertTrue(res["stdout"].endswith("END\n"))
        self.assertLess(len(res["stdout"]), server.STDOUT_KEEP + 200)

    def test_stderr_is_capped_too(self):
        res = self.run_code("import sys\nsys.stderr.write('e' * 100000)\nraise SystemExit(1)")
        self.assertFalse(res["ok"])
        self.assertLessEqual(len(res["error"]), server.STDERR_KEEP)

    def test_the_install_hint_names_the_python_that_runs_the_code(self):
        home = Path.home()
        self.assertEqual(server.pip_command(home / "app" / ".venv" / "bin" / "python"),
                         "~/app/.venv/bin/python -m pip install -r requirements.txt")
        if os.name == "posix":
            self.assertEqual(server.pip_command(home / "my app" / "python"), "~/'my app/python' -m pip install -r requirements.txt")
            self.assertEqual(server.pip_command("/opt/py/bin/python3"), "/opt/py/bin/python3 -m pip install -r requirements.txt")
        res = self.run_code("raise ModuleNotFoundError(\"No module named 'numpy'\")")
        self.assertTrue(res["error"].endswith(server.pip_command(sys.executable)))

    def test_a_cut_inside_a_multibyte_character_is_dropped_cleanly(self):
        tail = server._Tail(4)
        tail.add("aé✓".encode("utf-8"))  # 6 bytes; keeping the last 4 cuts é in half
        self.assertEqual(tail.text(), "✓")
        self.assertTrue(tail.cut)


@unittest.skipUnless(os.name == "posix", "process groups are POSIX only")
class StoppingTheServer(unittest.TestCase):
    """A run still going when the server stops is killed, and its temporary folder removed (LiveRuns.stop_all)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-stop-"))

    def tearDown(self):
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def test_stop_all_ends_a_run_in_progress(self):
        runs, result, marker = server.LiveRuns(), {}, self.tmp / "run.json"
        worker = threading.Thread(target=lambda: result.update(
            server.run_python(report_and_wait(marker), None, sys.executable, seconds=30, runs=runs)))
        worker.start()
        info = wait_for_json(marker)
        started = time.monotonic()
        self.assertEqual(runs.stop_all(), 1)
        worker.join(timeout=15)
        self.assertFalse(worker.is_alive(), "run_python returns once the script is killed")
        self.assertLess(time.monotonic() - started, 10, "it does not wait out the 30-second limit")
        self.assertTrue(gone(info["pid"]), "the script was killed")
        self.assertFalse(os.path.exists(os.path.dirname(info["cwd"])), "its temporary folder was removed")
        self.assertEqual((result["ok"], result["error"]), (False, "Stopped because the server is stopping."))
        again = server.run_python("print(1)", None, sys.executable, runs=runs)
        self.assertEqual((again["ok"], again["error"]), (False, "The server is stopping, so the code was not run."))
        self.assertEqual(runs.stop_all(), 0)

    def test_finished_runs_are_not_kept(self):
        runs = server.LiveRuns()
        self.assertTrue(server.run_python("print(1)", None, sys.executable, runs=runs)["ok"])
        self.assertEqual(runs.stop_all(), 0)


@unittest.skipUnless(HAS_PANDAS, "pandas is not installed for this Python (python3 -m pip install -r requirements.txt)")
class WithPandas(unittest.TestCase):
    def test_reads_the_practice_csv_files(self):
        files = built_data() / "grocery-app" / "files"
        code = ("import pandas as pd\n"
                "orders = pd.read_csv('orders.csv', parse_dates=['ordered_at'])\n"
                "print(len(orders), orders['order_id'].nunique(), int(orders['amount'].isna().sum()))\n")
        res = server.run_python(code, files, sys.executable)
        self.assertTrue(res["ok"], res.get("error"))
        self.assertEqual(res["stdout"], "1745 1678 53\n")


if __name__ == "__main__":
    unittest.main()
