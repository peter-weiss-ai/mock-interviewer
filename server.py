#!/usr/bin/env python3
"""Mock interviewer: a local, timed mock-interview screen. Python standard library only.

    python3 build_data.py        # once: build the practice databases under data/
    python3 server.py            # then open the address it prints (port 8770 unless --port says otherwise)
    python3 server.py --list     # the sessions by track, with their minutes, questions and parts

The server sends one page (index.html), runs the candidate's SQL against a read-only SQLite practice database and
their Python in a subprocess, and saves every answer and every run. Grading happens afterwards, outside the
server: the saved attempt is scored against a written rubric, and the review that produces is shown by the page.

Layout:
    sessions/<id>.json                       questions, time budgets, follow-ups (no answers in here)
    data/<dataset>/data.db, files/*.csv      practice data, built by build_data.py
    <data dir>/attempts/<id>/<started>.json  the candidate's answers; <started>.runs.jsonl logs every run;
                                             the grader adds <started>.score.md (.check.md for unscored drills)
    <data dir>/reviews/<id>.md               the review of a scored attempt, served by /api/review once it exists
    demo/<id>.attempt.json, demo/<id>.review.md   a sample attempt and its review per session, read only with --demo

This is a local tool, not a service. It listens on 127.0.0.1 only and runs whatever Python is typed into the page
with the rights of the user who started it. The checks below (Host, Origin, content type, a read-only SQL
authorizer) stop other web pages from reaching it, and every API call must carry the random key the server makes
when it starts (X-Mock-Token), so another program or another account on the same machine cannot use it without
that key. None of this is a sandbox for the code it runs, which gets a short environment with no API keys in it.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import errno
import hashlib
import hmac
import http.server
import importlib.util
import json
import os
import re
import secrets
import shlex
import shutil
import signal
import site
import socket
import socketserver
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import traceback
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent
DEFAULT_PORT = 8770
MAX_ROWS, COUNT_UP_TO = 200, 5000          # rows sent to the page, rows counted before the count shows as "5000+"
MAX_CELL_CHARS = 2000                      # longer text values are cut before they are sent to the page
SQL_SECONDS, PY_SECONDS = 5, 30            # the first pandas or scipy import after a restart can take several seconds
STDOUT_KEEP, STDERR_KEEP = 20000, 6000     # bytes of each stream kept (the last ones); the rest is read and dropped
MAX_BODY_BYTES = 1024 * 1024
MAX_SQL_CHARS = 100000                     # more than any answer needs; keeps the statement splitter quick
RESUME_HOURS = 4
REQUEST_TIMEOUT = 30                       # seconds a connection may stall while sending its request
SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,80}\Z")  # \Z: a trailing newline does not match
KINDS = ("sql", "python", "text")
RUNNABLE = ("sql", "python")
EDITORS = ("plain", "monaco")
# Session ids start with a track; the list is shown in this order, one heading per track.
TRACKS = (("sql", "SQL"), ("python", "Python and pandas"), ("stats", "Statistics"), ("experiments", "Experiments"),
          ("case", "Product cases"), ("evals", "AI evals"), ("ai", "AI product and technical"), ("behavioral", "Behavioral"),
          ("mock", "Full mock loops"))
# The optional Monaco editor is loaded from this pinned path and from nowhere else (see page_csp).
MONACO_BASE = "https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.52.2/min/"
BUILD_HINT = "Build it with: python3 build_data.py"
TOKEN_HEADER = "X-Mock-Token"              # the per-start key every /api/ request must carry
TOKEN_MESSAGE = ("This page doesn't have the key for this server. Open the address the server printed in its terminal "
                 "when it started: it ends in #t= and a key that changes every time the server starts.")
# What a Python run keeps from the server's environment: enough to find programs, keep the locale and time zone, and
# import the practice libraries (PYTHONPATH, and the user site through PYTHONUSERBASE below). Nothing else, so API
# keys, cloud credentials and agent sockets in the server's environment never reach the code typed into the page.
RUN_ENV_KEPT = ("PATH", "LANG", "LANGUAGE", "LC_ALL", "LC_CTYPE", "TZ", "TMPDIR", "TEMP", "TMP", "PYTHONPATH",
                "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT")


class AppError(Exception):
    """A problem to report to the page as JSON, with the HTTP status to use."""

    def __init__(self, status: int, message: str):
        super().__init__(message)
        self.status = status


# ---- SQL -----------------------------------------------------------------------------------------------------------
def _day(v):
    return dt.date.fromisoformat(str(v)[:10])


def _datediff(later, earlier):
    try:
        return (_day(later) - _day(earlier)).days
    except Exception:
        return None


def _date_trunc(unit, v):
    try:
        d, unit = _day(v), str(unit).lower()
    except Exception:
        return None
    if unit == "week":
        d -= dt.timedelta(days=d.weekday())  # Monday, as in Postgres
    elif unit == "month":
        d = d.replace(day=1)
    elif unit == "year":
        d = d.replace(month=1, day=1)
    elif unit != "day":
        return None
    return d.isoformat()


# Action codes from sqlite3.h. Older Python versions do not export every name, so each has its number as a fallback.
_SQLITE_PRAGMA = getattr(sqlite3, "SQLITE_PRAGMA", 19)
_READ_ACTIONS = frozenset((
    getattr(sqlite3, "SQLITE_READ", 20),
    getattr(sqlite3, "SQLITE_SELECT", 21),
    getattr(sqlite3, "SQLITE_FUNCTION", 31),
    getattr(sqlite3, "SQLITE_RECURSIVE", 33),
))
_READ_PRAGMAS = frozenset(("table_info", "table_xinfo", "table_list", "index_list", "index_info", "index_xinfo", "foreign_key_list"))
# Statements refused by their first word, with a clear message, before SQLite sees them. Anything else goes to SQLite,
# where a typo gets SQLite's own syntax error and the authorizer stops whatever is not a read.
_WRITE_KEYWORDS = frozenset(("INSERT", "UPDATE", "DELETE", "REPLACE", "UPSERT", "MERGE", "CREATE", "DROP", "ALTER", "ATTACH", "DETACH",
                             "VACUUM", "REINDEX", "ANALYZE", "BEGIN", "COMMIT", "END", "ROLLBACK", "SAVEPOINT", "RELEASE", "TRUNCATE"))
READ_ONLY_MESSAGE = "This editor is read-only. It runs queries that read the practice tables: SELECT, or WITH ... SELECT."


def _authorizer(action, arg1, arg2, db_name, source):
    """Allow reading and calling functions; deny everything else.

    Opening the file with mode=ro is not enough on its own: ATTACH can create and write another file, and so can
    VACUUM INTO. Denying by default also covers every write, PRAGMA settings and temporary tables.
    """
    if action in _READ_ACTIONS:
        return sqlite3.SQLITE_OK
    if action == _SQLITE_PRAGMA and str(arg1).lower() in _READ_PRAGMAS:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def open_db(path):
    """Open a practice database for reading only, with the two date helpers the sessions use."""
    con = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)  # as_uri() escapes #, ?, % and spaces
    con.create_function("datediff", 2, _datediff, deterministic=True)
    con.create_function("date_trunc", 2, _date_trunc, deterministic=True)
    con.set_authorizer(_authorizer)
    return con


def split_sql(code):
    """The statements in `code`, split at the semicolons that end one (not those inside strings or comments)."""
    out, start = [], 0
    for i, c in enumerate(code):
        if c == ";" and sqlite3.complete_statement(code[start:i + 1]):
            out.append(code[start:i + 1].strip())
            start = i + 1
    if code[start:].strip():
        out.append(code[start:].strip())
    return out


def _first_keyword(statement):
    """The first word of a statement, skipping comments, blank space and opening brackets."""
    s = statement
    while True:
        s = s.lstrip(" \t\r\n(;")
        if s.startswith("--"):
            s = s.partition("\n")[2]
        elif s.startswith("/*"):
            s = s.partition("*/")[2]
        else:
            break
    m = re.match(r"[A-Za-z_]+", s)
    return m.group(0).upper() if m else ""


def _cell(v):
    """One result value in a form that JSON and the page can carry."""
    if isinstance(v, bytes):
        v = v[: MAX_CELL_CHARS // 2].hex() + ("…" if len(v) > MAX_CELL_CHARS // 2 else "")
    elif isinstance(v, float) and (v != v or v in (float("inf"), float("-inf"))):
        v = str(v)  # JSON has no Infinity or NaN
    elif isinstance(v, str) and len(v) > MAX_CELL_CHARS:
        v = v[:MAX_CELL_CHARS] + "…"
    return v


def run_sql(db, code, seconds=SQL_SECONDS):
    """Run the statements in `code` against the database at `db` and return the last result set."""
    started = time.monotonic()
    if len(code) > MAX_SQL_CHARS:
        return {"ok": False, "error": "That is more SQL than this editor runs at once (%s characters; the limit is %s)."
                % (format(len(code), ","), format(MAX_SQL_CHARS, ","))}
    statements = [s for s in split_sql(code) if _first_keyword(s)]
    if not statements:
        return {"ok": False, "error": "Nothing to run."}
    for st in statements:
        if _first_keyword(st) in _WRITE_KEYWORDS:
            return {"ok": False, "error": "%s (This statement starts with %s.)" % (READ_ONLY_MESSAGE, _first_keyword(st))}
    try:
        con = open_db(db)
    except sqlite3.Error as e:
        return {"ok": False, "error": "The practice database could not be opened (%s). %s" % (e, BUILD_HINT)}
    deadline = started + seconds
    con.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 20000)
    if hasattr(con, "setlimit"):  # Python 3.11+: no single text or blob value over 10 MB
        con.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 10 * 1024 * 1024)
    result = None
    try:
        for st in statements:
            cur = con.execute(st)
            if cur.description:
                kept, counted = [], 0
                for row in cur:  # one row at a time: only the rows shown are kept, the rest are only counted
                    counted += 1
                    if counted <= MAX_ROWS:
                        kept.append([_cell(v) for v in row])
                    if counted > COUNT_UP_TO:
                        break
                result = {
                    "columns": [c[0] for c in cur.description],
                    "rows": kept,
                    "rowCount": min(counted, COUNT_UP_TO),
                    "more": counted > COUNT_UP_TO,
                }
    except (sqlite3.Error, sqlite3.Warning) as e:
        msg = str(e)
        if "interrupted" in msg:
            msg = "Stopped after %g seconds. Check for a join that multiplies rows." % seconds
        elif "not authorized" in msg or "authorization denied" in msg or "readonly" in msg:
            msg = READ_ONLY_MESSAGE
        return {"ok": False, "error": msg}
    finally:
        con.close()
    if result is None:
        return {"ok": False, "error": "That ran, but it returned no result set. End with a SELECT."}
    result.update(ok=True, ms=round((time.monotonic() - started) * 1000))
    return result


# ---- Python (for the pandas, statistics and calculator parts) ------------------------------------------------------
class _Tail:
    """The last `keep` bytes of a stream, plus a count of everything that went past, so memory stays bounded."""

    def __init__(self, keep):
        self.keep, self.buf, self.total = keep, bytearray(), 0

    def add(self, chunk):
        self.total += len(chunk)
        self.buf += chunk
        if len(self.buf) > self.keep:
            del self.buf[: len(self.buf) - self.keep]

    @property
    def cut(self):
        return self.total > len(self.buf)

    def text(self):
        data = bytes(self.buf)
        if self.cut:  # the cut may have landed inside a multi-byte character: drop what is left of it
            skip = 0
            while skip < min(4, len(data)) and data[skip] & 0xC0 == 0x80:
                skip += 1
            data = data[skip:]
        return data.decode("utf-8", errors="replace")


def _drain(pipe, tail):
    """Read a pipe to its end, keeping only the tail. Runs in its own thread so the child never blocks on a full pipe."""
    fd = pipe.fileno()
    while True:
        try:
            chunk = os.read(fd, 65536)
        except OSError:
            break
        if not chunk:
            break
        tail.add(chunk)


def _kill_group(proc):
    """Stop the script and anything it started. On POSIX the script runs in its own session, so one signal to the
    process group reaches its children too. On Windows this is best effort (not covered by the tests)."""
    if os.name == "posix":
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass  # nothing is left in the group
        return
    try:
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL, timeout=10)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass


def pip_command(exe):
    """The command that installs requirements.txt into the Python at `exe`, written from ~ when under the home folder."""
    path = str(exe)
    try:
        shown = "~/" + Path(path).relative_to(Path.home()).as_posix()
    except ValueError:
        shown = path
    if " " in shown:
        shown = '"%s"' % shown if os.name == "nt" else shlex.quote(shown).replace("'~/", "~/'", 1)
    return "%s -m pip install -r requirements.txt" % shown


class LiveRuns:
    """The Python runs still going, so that a server that is stopping can end them too: they would run on otherwise.

    A script runs in its own process session, so that a runaway can be stopped with everything it started. That also
    means Ctrl+C in the terminal never reaches it, and the thread that enforces the time limit dies with the server:
    stop_all() is what main() calls when the server stops.
    """

    def __init__(self):
        self._lock = threading.Lock()
        self._live = {}  # Popen -> the run's temporary folder
        self.closed = False

    def start(self, args, tmp, **popen_args):
        """Start and register a script. Returns None, starting nothing, once stop_all() has been called."""
        with self._lock:
            if self.closed:
                return None
            proc = subprocess.Popen(args, **popen_args)
            self._live[proc] = tmp
            return proc

    def finished(self, proc):
        with self._lock:
            self._live.pop(proc, None)

    def stop_all(self):
        """Kill every run still going (with the processes in its group) and remove its temporary folder. Returns how
        many there were. No run can start after this."""
        with self._lock:
            self.closed = True
            live, self._live = list(self._live.items()), {}
        for proc, tmp in live:
            _kill_group(proc)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pass
            shutil.rmtree(tmp, ignore_errors=True)
        return len(live)


LIVE_RUNS = LiveRuns()


def run_env(home):
    """The environment a Python run gets: the names in RUN_ENV_KEPT, a fresh HOME inside the run's temporary folder,
    and the server's user site folder (so a library installed with pip --user still imports)."""
    env = {k: os.environ[k] for k in RUN_ENV_KEPT if k in os.environ}
    env.setdefault("PATH", os.defpath)
    env.update(HOME=home, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    if os.name == "nt":
        env["USERPROFILE"] = home
    try:
        env["PYTHONUSERBASE"] = site.getuserbase()
    except Exception:  # an embedded or unusual Python without a user base: there is no user site to keep
        pass
    return env


def run_python(code, files_dir=None, exe=None, seconds=PY_SECONDS, runs=None):
    """Run `code` as a script and return what it printed.

    The script's working directory is a temporary copy of `files_dir` (the dataset's CSV files), so nothing it does
    there can change the practice data. It is stopped after `seconds`, together with the processes it started that
    stay in its process group, and so is any run still going when the server stops (`runs`, LIVE_RUNS by default).
    Output is read as it is produced and only the tail is kept. The script gets the short environment of run_env(),
    with a HOME of its own that is removed with the rest of the temporary folder. None of this is a sandbox: the
    script runs as the user who started the server and can reach any file that user can.
    """
    exe = exe or sys.executable
    runs = LIVE_RUNS if runs is None else runs
    started = time.monotonic()
    tmp = tempfile.mkdtemp(prefix="mock-interviewer-run-")
    try:
        work = os.path.join(tmp, "work")
        if files_dir and os.path.isdir(str(files_dir)):
            shutil.copytree(str(files_dir), work)
        else:
            os.mkdir(work)
        script = os.path.join(tmp, "answer.py")
        with open(script, "w", encoding="utf-8", newline="\n") as f:
            f.write(code)
        home = os.path.join(tmp, "home")
        os.mkdir(home)
        env = run_env(home)
        if os.name == "posix":
            own_group = {"start_new_session": True}
        else:
            own_group = {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)}
        try:
            proc = runs.start([exe, script], tmp, cwd=work, env=env, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, **own_group)
        except OSError as e:
            return {"ok": False, "error": "Could not start Python (%s): %s" % (exe, e)}
        if proc is None:
            return {"ok": False, "error": "The server is stopping, so the code was not run."}
        try:
            return _collect(proc, script, work, exe, seconds, started, runs)
        finally:
            runs.finished(proc)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _collect(proc, script, work, exe, seconds, started, runs):
    """Wait for a started script (at most `seconds`), stop what is left of it and build run_python's result."""
    out, err = _Tail(STDOUT_KEEP), _Tail(STDERR_KEEP)
    readers = [threading.Thread(target=_drain, args=(proc.stdout, out), daemon=True),
               threading.Thread(target=_drain, args=(proc.stderr, err), daemon=True)]
    for t in readers:
        t.start()
    timed_out = False
    try:
        proc.wait(timeout=seconds)
    except subprocess.TimeoutExpired:
        timed_out = True
    _kill_group(proc)  # after a timeout this stops the script; after a normal exit it stops anything left behind
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
    for t, pipe in zip(readers, (proc.stdout, proc.stderr)):
        t.join(timeout=2)
        if not t.is_alive():  # a reader that is still waiting keeps its pipe; closing it here could block
            pipe.close()
    stdout = out.text()
    if out.cut:
        stdout = "[output cut: showing the last %s of %s bytes]\n%s" % (format(len(out.buf), ","), format(out.total, ","),
                                                                     stdout)
    result = {"ok": proc.returncode == 0 and not timed_out, "stdout": stdout,
              "ms": round((time.monotonic() - started) * 1000)}
    if out.cut:
        result["truncated"] = True
    if timed_out:
        result["error"] = "Stopped after %g seconds." % seconds
    elif proc.returncode and runs.closed:
        result["error"] = "Stopped because the server is stopping."
    elif proc.returncode:
        text = err.text()
        for path, shown in ((os.path.realpath(script), "answer.py"), (script, "answer.py"),
                            (os.path.realpath(work) + os.sep, ""), (work + os.sep, "")):
            text = text.replace(path, shown)
        if not text.strip():
            text = "The script exited with status %d and wrote nothing to stderr." % proc.returncode
        if re.search(r"No module named '(pandas|numpy|scipy)", text):
            text += ("\nThe practice libraries are not installed for the Python that runs this server. "
                     "Install them with: " + pip_command(exe))
        result["error"] = text
    return result


# ---- reviews -------------------------------------------------------------------------------------------------------
REVIEW_LABEL = re.compile(r"^\*\*(The question|Solution|Why it[’']s right|What you did):?\*\*:?\s*(.*)$")
REVIEW_FIELD = {"The question": "question", "Solution": "solution", "What you did": "result"}


def parse_review(text, order):
    """Parse a review file into {intro, remember, parts: {"<question id>/<part id>": [section, ...]}}.

    The file is "# title", an intro, then one "## heading" section per session part, in the session's order (`order`
    lists the part keys), then "## What to remember". A section that belongs to a particular part (two follow-up
    questions inside one part, say) carries <!-- part: <question id>/<part id> --> under its heading. Inside a section,
    **The question:**, **Solution**, **Why it's right** and **What you did:** start the fields; the rest of the
    "What you did:" line is the one-line result.
    """
    chunks = re.split(r"^## +(.+?)\s*$", text.replace("\r\n", "\n"), flags=re.M)
    out = {"intro": re.sub(r"^# .*\n?", "", chunks[0]).strip(), "remember": "", "parts": {}}
    nxt = 0
    for heading, body in zip(chunks[1::2], chunks[2::2]):
        if heading.lower() == "what to remember":
            out["remember"] = body.strip()
            continue
        m = re.search(r"<!--\s*part:\s*([\w-]+/[\w-]+)\s*-->", body)
        if m:
            key, body = m.group(1), body.replace(m.group(0), "")
            if key not in order:
                raise AppError(500, "The review section '%s' names a part the session doesn't have: %s" % (heading, key))
        elif nxt < len(order):
            key = order[nxt]
        else:
            raise AppError(500, "The review has more sections than the session has parts (at '%s')" % heading)
        nxt = max(nxt, order.index(key) + 1)
        sec, field = {"heading": heading, "question": "", "solution": "", "why": "", "result": "", "did": ""}, None
        for line in body.splitlines():
            lm = REVIEW_LABEL.match(line)
            if lm:
                field = REVIEW_FIELD.get(lm.group(1), "why")
                sec[field] = lm.group(2)
                if field == "result":
                    field = "did"
                continue
            if field:
                sec[field] += "\n" + line
        out["parts"].setdefault(key, []).append({k: v.strip() for k, v in sec.items()})
    return out


# ---- the page's Content-Security-Policy ----------------------------------------------------------------------------
def _inline_hashes(html, tag):
    """CSP hash sources for the inline <script> or <style> blocks of the page."""
    bodies = re.findall(r"<%s\b[^>]*>(.*?)</%s\s*>" % (tag, tag), html, flags=re.S | re.I)
    return ["'sha256-%s'" % base64.b64encode(hashlib.sha256(b.encode("utf-8")).digest()).decode("ascii") for b in bodies]


def page_csp(html, editor="plain"):
    """The policy sent with index.html.

    By default the only script and the only stylesheet allowed are the ones written in the page itself, matched by
    hash, and the page may talk to nothing but this server. With --editor monaco the policy also admits the pinned
    Monaco path on cdnjs: its scripts, its stylesheet and font, the styles it injects, and its worker.
    """
    scripts, styles = _inline_hashes(html, "script"), _inline_hashes(html, "style")
    policy = {
        "default-src": ["'none'"],
        "script-src": scripts or ["'none'"],
        "style-src": styles or ["'none'"],
        "connect-src": ["'self'"],
        "img-src": ["data:"],
        "base-uri": ["'none'"],
        "form-action": ["'none'"],
        "frame-ancestors": ["'none'"],
    }
    if editor == "monaco":
        policy["script-src"] = scripts + [MONACO_BASE]
        policy["style-src"] = ["'unsafe-inline'", MONACO_BASE]  # a hash here would switch 'unsafe-inline' off
        policy["font-src"] = [MONACO_BASE, "data:"]
        policy["worker-src"] = ["data:", "blob:"]
    return "; ".join("%s %s" % (k, " ".join(v)) for k, v in policy.items())


API_CSP = "default-src 'none'; frame-ancestors 'none'"
ATTEMPT_ID = re.compile(r"^(\d{8}-\d{6})(?:-(\d+))?\Z")


def attempt_order(attempt_id):
    """Sort key that puts attempts in the order they were started: 20431212-193000, then 20431212-193000-2, ..."""
    m = ATTEMPT_ID.match(attempt_id)
    return (m.group(1), int(m.group(2) or 1)) if m else (attempt_id, 0)


def shown_path(path, root):
    """A folder as the page shows it: relative to the repo when inside it, from ~ when under the home folder."""
    path = Path(path)
    for base, prefix in ((Path(root), ""), (Path.home(), "~/")):
        try:
            return prefix + path.relative_to(base).as_posix() + "/"
        except ValueError:
            continue
    return path.as_posix() + "/"


# ---- sessions, attempts and reviews on disk ------------------------------------------------------------------------
class App:
    """Where everything lives, and the operations the HTTP handler calls."""

    def __init__(self, root=HERE, user_dir=None, demo=False, editor="plain", python=None, log=None, token=None):
        self.root = Path(root).resolve()
        self.token = token or secrets.token_urlsafe(32)  # a new key on every start; the page gets it from the address
        self.page = self.root / "index.html"
        self.sessions_dir = self.root / "sessions"
        self.datasets_dir = self.root / "data"
        self.demo_dir = self.root / "demo" if demo else None
        self.user_dir = Path(user_dir).expanduser().resolve() if user_dir else self.root / "userdata"
        self.attempts_dir = self.user_dir / "attempts"
        self.reviews_dir = self.user_dir / "reviews"
        self.editor = editor if editor in EDITORS else "plain"
        self.python = python or sys.executable
        self.log = log if log is not None else (lambda line: sys.stderr.write(line + "\n"))
        self._write_lock = threading.RLock()
        self._last_save = {}  # (session, attempt) -> (page, seq, savedAt) of the newest save written (see save_attempt)

    # -- sessions --
    def session_path(self, sid):
        if not isinstance(sid, str) or not SAFE_ID.match(sid):
            raise AppError(404, "unknown session")
        path = self.sessions_dir / (sid + ".json")
        if not path.is_file():
            raise AppError(404, "unknown session")
        return path

    def read_session(self, sid):
        """The session file as a dict, after a check that it has the shape the page relies on."""
        path = self.session_path(sid)
        where = "sessions/%s.json" % sid
        try:
            s = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise AppError(500, "%s could not be read as JSON: %s" % (where, e))
        problem = None
        if not isinstance(s, dict):
            problem = "the top level is not an object"
        elif s.get("id") != sid:
            problem = "its id is %r, not the file name" % (s.get("id"),)
        elif not isinstance(s.get("title"), str) or not isinstance(s.get("minutes"), (int, float)) or isinstance(s.get("minutes"), bool):
            problem = "it needs a text title and a number of minutes"
        elif not isinstance(s.get("rules"), list) or not isinstance(s.get("questions"), list) or not s["questions"]:
            problem = "it needs a list of rules and at least one question"
        else:
            for q in s["questions"]:
                parts = q.get("parts") if isinstance(q, dict) else None
                if not isinstance(parts, list) or not parts or not isinstance(q.get("id"), str) or not isinstance(q.get("label"), str) \
                        or not isinstance(q.get("minutes"), (int, float)):
                    problem = "every question needs an id, a label, minutes and at least one part"
                    break
                if any(not isinstance(p, dict) or not isinstance(p.get("id"), str) or not isinstance(p.get("label"), str)
                       or p.get("kind") not in KINDS for p in parts):
                    problem = "every part of question %r needs an id, a label and a kind of sql, python or text" % q["id"]
                    break
        if problem:
            raise AppError(500, "%s is not a valid session file: %s" % (where, problem))
        return s

    def dataset_dir(self, s):
        """The folder of the session's practice data, or None when the session names no dataset."""
        name = s.get("dataset")
        if not name:
            return None
        if not isinstance(name, str) or not SAFE_ID.match(name):
            raise AppError(500, "sessions/%s.json names a dataset that is not a plain folder name" % s["id"])
        folder = self.datasets_dir / name
        if not folder.is_dir():
            raise AppError(503, "The practice data for this session (data/%s) has not been built yet. %s" % (name, BUILD_HINT))
        return folder

    def database(self, s):
        """The session's SQLite file. Raises a clear error when there is none to query."""
        folder = self.dataset_dir(s)
        if folder is None:
            raise AppError(400, "This session has no practice database, so there is nothing to run SQL against.")
        db = folder / "data.db"
        if not db.is_file():
            raise AppError(503, "data/%s has no data.db. %s" % (s["dataset"], BUILD_HINT))
        return db

    def load_session(self, sid):
        """The session as the page needs it: the file, plus the first rows of every table it lists."""
        s = self.read_session(sid)
        listed = [t for q in s["questions"] for t in q.get("tables") or []]
        if listed:
            if not s.get("dataset"):
                raise AppError(500, "sessions/%s.json lists tables but names no dataset" % sid)
            con = open_db(self.database(s))
            try:
                for t in listed:
                    name = str(t.get("name"))
                    try:
                        cur = con.execute('SELECT * FROM "%s" LIMIT 5' % name.replace('"', '""'))
                    except sqlite3.Error:
                        raise AppError(500, "sessions/%s.json lists the table '%s', which is not in data/%s/data.db. Rebuild the data "
                                            "(python3 build_data.py) or correct the session file." % (sid, name, s["dataset"]))
                    t["preview"] = {"columns": [c[0] for c in cur.description], "rows": [[_cell(v) for v in r] for r in cur.fetchall()]}
            finally:
                con.close()
        s["hasReview"] = self.review_path(sid).is_file()
        s["editor"] = self.editor
        s["demo"] = self.demo_dir is not None
        s["savedTo"] = ("a temporary folder, removed when the server stops: attempts/%s/" % sid) if self.demo_dir is not None \
            else shown_path(self.attempts_dir / sid, self.root)
        return s

    @staticmethod
    def track(sid):
        """(position, label) of the session's track, taken from the start of its id."""
        for i, (prefix, label) in enumerate(TRACKS):
            if sid.startswith(prefix + "-"):
                return i, label
        return len(TRACKS), "Other"

    def list_sessions(self):
        out = []
        for path in sorted(self.sessions_dir.glob("*.json"), key=lambda p: (self.track(p.stem)[0], p.stem)):
            sid = path.stem
            if not SAFE_ID.match(sid):
                continue
            try:
                s = self.read_session(sid)
            except AppError as e:
                out.append({"id": sid, "title": sid, "track": self.track(sid)[1], "summary": "", "minutes": 0, "attempts": 0,
                            "review": False, "error": str(e)})
                continue
            attempts = len(list((self.attempts_dir / sid).glob("*.json"))) if (self.attempts_dir / sid).is_dir() else 0
            item = {"id": sid, "title": s["title"], "track": self.track(sid)[1], "summary": s.get("summary", ""), "minutes": s["minutes"],
                    "attempts": attempts, "review": self.review_path(sid).is_file()}
            if self.demo_dir is not None:
                item["sample"] = item["review"]  # with --demo the review is the bundled sample, not one of yours
            name = s.get("dataset")
            if name and not (isinstance(name, str) and SAFE_ID.match(name) and (self.datasets_dir / name).is_dir()):
                item["dataMissing"] = True
            out.append(item)
        return out

    # -- attempts --
    def attempt_path(self, sid, attempt_id, suffix=".json"):
        self.session_path(sid)
        if not isinstance(attempt_id, str) or not SAFE_ID.match(attempt_id):
            raise AppError(400, "unknown attempt")
        return self.attempts_dir / sid / (attempt_id + suffix)

    def _private_folder(self, folder):
        """Make sure a session's attempts folder exists. The folders made here (the data folder, attempts/ and the
        session's own) are for this user only (0700), because they hold answers and run logs. A folder that is
        already there keeps the permissions it has."""
        for made in (self.user_dir, self.attempts_dir, folder):
            made.mkdir(mode=0o700, parents=True, exist_ok=True)

    def _write_json(self, path, obj):
        """Write through a temporary file and a rename, so a crash never leaves half an attempt on disk. The
        temporary file is made for this user only (0600), and the attempt keeps that."""
        self._private_folder(path.parent)
        with self._write_lock:
            fd, tmp = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    f.write(json.dumps(obj, indent=1, ensure_ascii=False))
                os.replace(tmp, str(path))
            except BaseException:
                try:
                    os.unlink(tmp)
                except OSError:
                    pass
                raise

    def start_attempt(self, sid):
        self.session_path(sid)
        now = dt.datetime.now()
        base = now.strftime("%Y%m%d-%H%M%S")
        with self._write_lock:  # the check and the write together, so two starts in the same second get two files
            attempt_id, n = base, 1
            while self.attempt_path(sid, attempt_id).exists():
                n += 1
                attempt_id = "%s-%d" % (base, n)
            attempt = {"session": sid, "attemptId": attempt_id, "savedAt": now.isoformat(timespec="seconds"),
                       "state": {"startedAt": int(time.time() * 1000)}}
            self._write_json(self.attempt_path(sid, attempt_id), attempt)
        return attempt

    def save_attempt(self, sid, attempt_id, state, page=None, seq=None):
        """Write the page's state for an attempt.

        Saves are separate requests on a threaded server, so two of them can be handled in either order. The page
        numbers its saves: `page` names one open copy of the page and `seq` counts up from 1. A save that arrives
        after a newer one from the same page is dropped instead of overwriting it (the reply says "stale"). Saves
        without both fields are always written.
        """
        path = self.attempt_path(sid, attempt_id)
        if not isinstance(state, dict):
            raise AppError(400, "state must be a JSON object")
        if not path.is_file():
            raise AppError(404, "unknown attempt: start the session first")
        attempt = {"session": sid, "attemptId": attempt_id, "savedAt": dt.datetime.now().isoformat(timespec="seconds"),
                   "state": state}
        ordered = isinstance(page, str) and 0 < len(page) <= 64 and type(seq) is int
        with self._write_lock:
            if ordered:
                last = self._last_save.get((sid, attempt_id))
                if last and last[0] == page and seq <= last[1]:
                    return {"ok": True, "savedAt": last[2], "stale": True}
            try:
                self._write_json(path, attempt)
            except RecursionError:
                raise AppError(400, "The attempt is nested too deeply to save.")
            if ordered:
                self._last_save[(sid, attempt_id)] = (page, seq, attempt["savedAt"])
        return {"ok": True, "savedAt": attempt["savedAt"]}

    def open_attempt(self, sid):
        """The newest unfinished attempt, so it can be resumed: a paused one at any time, one left running only
        within RESUME_HOURS of its start."""
        self.session_path(sid)
        folder = self.attempts_dir / sid
        if not folder.is_dir():
            return None
        for p in sorted(folder.glob("*.json"), key=lambda p: attempt_order(p.stem), reverse=True):
            try:
                a = json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            st = a.get("state") if isinstance(a, dict) else None
            if not isinstance(st, dict):
                continue
            started = st.get("startedAt") if isinstance(st.get("startedAt"), (int, float)) else 0
            if not st.get("finishedAt") and (st.get("pausedAt") or time.time() * 1000 - started < RESUME_HOURS * 3600 * 1000):
                return a
            return None
        return None

    def log_run(self, sid, attempt_id, entry):
        """Add one run to the attempt's log. The log holds the code and what it printed, so it is created for this
        user only (0600), like the attempt beside it."""
        path = self.attempt_path(sid, attempt_id, ".runs.jsonl")
        line = json.dumps(entry, ensure_ascii=False) + "\n"
        with self._write_lock:
            fd = os.open(str(path), os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
            with os.fdopen(fd, "a", encoding="utf-8") as f:
                f.write(line)

    # -- running code --
    def run(self, body):
        """POST /api/run: run one piece of SQL or Python for a session and, unless it comes from the review screen,
        log it against the attempt."""
        s = self.read_session(body.get("session"))
        sid = s["id"]
        lang, code = body.get("lang", "sql"), body.get("code", "")
        if lang not in RUNNABLE:
            raise AppError(400, "Only sql and python can be run here, not %r." % (lang,))
        if not isinstance(code, str):
            raise AppError(400, "code must be text")
        from_review = bool(body.get("review"))
        if not from_review and not self.attempt_path(sid, body.get("attemptId")).is_file():
            raise AppError(404, "unknown attempt: start the session first")
        if lang == "sql":
            res = run_sql(self.database(s), code)
        else:
            folder = self.dataset_dir(s)
            res = run_python(code, folder / "files" if folder else None, self.python)
        self.log("%s run %s %s %s %s ms%s" % (time.strftime("%H:%M:%S"), lang, sid, "ok" if res["ok"] else "error", res.get("ms", "-"),
                                              " (review screen)" if from_review else ""))
        if from_review:
            return res
        entry = {"at": dt.datetime.now().isoformat(timespec="seconds"), "question": body.get("question"), "part": body.get("part"),
                 "lang": lang, "code": code, "ok": res["ok"]}
        entry.update({k: res[k] for k in ("error", "rowCount", "columns", "stdout") if k in res})
        if res.get("rows") is not None:
            entry["firstRows"] = res["rows"][:25]
        self.log_run(sid, body.get("attemptId"), entry)
        return res

    # -- reviews --
    def review_path(self, sid):
        if self.demo_dir is not None:
            return self.demo_dir / (sid + ".review.md")
        return self.reviews_dir / (sid + ".md")

    def reviewed_attempt(self, sid):
        """The attempt a review is about: with --demo the bundled sample, otherwise the newest attempt that has a
        score or check file beside it. Returns None when there is none."""
        if self.demo_dir is not None:
            path = self.demo_dir / (sid + ".attempt.json")
        else:
            folder = self.attempts_dir / sid
            scored = sorted({p.name.split(".")[0] for p in folder.glob("*.*.md")}, key=attempt_order,
                            reverse=True) if folder.is_dir() else []
            path = next((folder / (a + ".json") for a in scored if SAFE_ID.match(a) and (folder / (a + ".json")).is_file()), None)
        if path is None or not path.is_file():
            return None
        try:
            attempt = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise AppError(500, "The saved attempt for this review could not be read: %s" % e)
        if not isinstance(attempt, dict) or not isinstance(attempt.get("state"), dict):
            raise AppError(500, "The saved attempt for this review is not in the expected shape")
        return attempt

    def load_review(self, sid):
        s = self.read_session(sid)
        path = self.review_path(sid)
        if not path.is_file():
            raise AppError(404, "no review yet: take the session, then have it scored")
        order = ["%s/%s" % (q["id"], p["id"]) for q in s["questions"] for p in q["parts"]]
        try:
            out = parse_review(path.read_text(encoding="utf-8"), order)
        except OSError as e:
            raise AppError(500, "The review file could not be read: %s" % e)
        attempt = self.reviewed_attempt(sid)
        if attempt is not None:
            out["attempt"] = attempt
            out["attemptId"] = str(attempt.get("attemptId") or "sample")
        return out

    def page_bytes(self):
        """index.html with its line endings normalized, which is the text a browser hashes for the policy."""
        try:
            return self.page.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        except OSError as e:
            raise AppError(500, "index.html could not be read: %s" % e)


# ---- HTTP ----------------------------------------------------------------------------------------------------------
class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "MockInterviewer/1"
    timeout = REQUEST_TIMEOUT

    def log_message(self, fmt, *args):
        if len(args) > 1 and str(args[1]).startswith(("4", "5")):
            line = "%s %s" % (self.log_date_time_string(), fmt % args)
            self.server.app.log("".join(c if c.isprintable() else "?" for c in line))

    def local_only(self):
        """True for requests that come from this server's own page (or straight from the address bar).

        The Host check stops DNS rebinding: a hostile site whose name is pointed at 127.0.0.1 sends its own name.
        The Origin check, port included, stops pages on other sites and on other local ports. Sec-Fetch-Site is a
        second opinion from the browser for the API paths, where a request should only ever be same-origin.
        """
        port = self.server.server_address[1]
        hosts = {"localhost:%d" % port, "127.0.0.1:%d" % port}
        if port == 80:
            hosts |= {"localhost", "127.0.0.1"}
        if (self.headers.get("Host") or "").strip().lower() not in hosts:
            return False
        origin = self.headers.get("Origin")
        if origin is not None and origin.strip().lower() not in {"http://" + h for h in hosts}:
            return False
        fetch_site = (self.headers.get("Sec-Fetch-Site") or "").strip().lower()
        if fetch_site and self.on_api() and fetch_site not in ("same-origin", "none"):
            return False
        return True

    def on_api(self):
        """True when the request is for an /api/ path, read the way the routes read it. Every check that asks
        "is this an API call?" uses this, so a request line written as a full address (GET http://host/api/...)
        is treated like the plain path."""
        return urlparse(self.path).path.startswith("/api/")

    def has_key(self):
        """True when the request carries this server's key. Every /api/ path needs it; the page itself does not,
        since index.html holds no key: the page reads it from the address the server printed."""
        given = (self.headers.get(TOKEN_HEADER) or "").strip()
        return hmac.compare_digest(given.encode("utf-8", "surrogateescape"), self.server.app.token.encode("ascii"))

    def send(self, code, body, ctype="application/json", csp=API_CSP):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", csp)
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def answer(self, route):
        """Run one route and turn every outcome, an unexpected exception included, into a JSON response."""
        try:
            if not self.local_only():
                return self.send(403, {"error": "This server only answers its own page, opened at localhost or 127.0.0.1 "
                                                "on its own port."})
            if self.on_api() and not self.has_key():
                self.close_connection = True  # a POST body is left unread
                return self.send(403, {"error": TOKEN_MESSAGE})
            route()
        except AppError as e:
            self.send(e.status, {"error": str(e)})
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True  # the browser went away mid-response
        except Exception as e:
            self.server.app.log(traceback.format_exc().rstrip())
            try:
                self.send(500, {"error": "The server hit an unexpected error (%s: %s). The details are in its terminal."
                                         % (type(e).__name__, e)})
            except OSError:
                self.close_connection = True

    def do_GET(self):
        self.answer(self.get)

    def do_POST(self):
        self.answer(self.post)

    def refuse_method(self):
        self.close_connection = True
        self.send(405, {"error": "Only GET and POST are supported."})

    do_HEAD = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = refuse_method

    def get(self):
        app = self.server.app
        url = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        if url.path in ("/", "/index.html"):
            page = app.page_bytes()
            return self.send(200, page, "text/html", page_csp(page.decode("utf-8", errors="replace"), app.editor))
        if url.path == "/api/sessions":
            return self.send(200, app.list_sessions())
        if url.path == "/api/session":
            return self.send(200, app.load_session(q.get("id")))
        if url.path == "/api/review":
            return self.send(200, app.load_review(q.get("session")))
        if url.path == "/api/attempt":
            return self.send(200, {"attempt": app.open_attempt(q.get("session"))})
        self.send(404, {"error": "not found"})

    def read_body(self):
        """The POST body as a dict. Anything else is refused before it is read into memory."""
        self.close_connection = True  # one request per connection keeps an unread or oversized body from being reparsed
        media_type = (self.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        if media_type != "application/json":
            # a cross-site form or a "simple" fetch can send text/plain without a preflight; JSON cannot
            raise AppError(415, "POST bodies must have Content-Type: application/json")
        try:
            length = int(self.headers.get("Content-Length") or "")
        except ValueError:
            raise AppError(411, "POST requests need a Content-Length")
        if length < 0:
            raise AppError(400, "bad Content-Length")
        if length > MAX_BODY_BYTES:
            left = min(length, 8 * MAX_BODY_BYTES)  # read a bounded amount so the sender sees the answer, then hang up
            try:
                while left > 0:
                    chunk = self.rfile.read(min(left, 65536))
                    if not chunk:
                        break
                    left -= len(chunk)
            except OSError:
                pass
            raise AppError(413, "The request body is larger than %d bytes." % MAX_BODY_BYTES)
        try:
            raw = self.rfile.read(length)
        except OSError:
            raise AppError(408, "The request body did not arrive in time.")
        if len(raw) < length:
            raise AppError(400, "The request body is shorter than its Content-Length.")
        try:
            body = json.loads(raw.decode("utf-8"))
        except (ValueError, RecursionError):  # ValueError includes bad UTF-8; RecursionError is very deep nesting
            raise AppError(400, "The request body is not valid JSON.")
        if not isinstance(body, dict):
            raise AppError(400, "The request body must be a JSON object.")
        return body

    def post(self):
        app = self.server.app
        path = urlparse(self.path).path
        if path not in ("/api/start", "/api/save", "/api/run"):
            self.close_connection = True
            return self.send(404, {"error": "not found"})
        body = self.read_body()
        if path == "/api/start":
            return self.send(200, app.start_attempt(body.get("session")))
        if path == "/api/save":
            return self.send(200, app.save_attempt(body.get("session"), body.get("attemptId"), body.get("state", {}),
                                                   body.get("page"), body.get("seq")))
        return self.send(200, app.run(body))


class Server(http.server.ThreadingHTTPServer):
    """The HTTP server, bound to the loopback address only."""

    daemon_threads = True
    allow_reuse_address = os.name != "nt"  # on Windows this option would let a second copy share the port

    def __init__(self, app, port=DEFAULT_PORT):
        self.app = app
        super().__init__(("127.0.0.1", port), Handler)

    def server_bind(self):
        socketserver.TCPServer.server_bind(self)  # skip HTTPServer's reverse DNS lookup of its own address
        self.server_name, self.server_port = "localhost", self.server_address[1]


def port_answers(port, timeout=0.5):
    """True when something already accepts connections on 127.0.0.1:port. Binding alone does not always tell: on
    macOS a listener on every address (0.0.0.0) still lets this server bind 127.0.0.1 and take its local traffic."""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=timeout):
            return True
    except OSError:
        return False


def session_table(app):
    """The sessions as plain text, grouped by track as the page lists them, with each track's totals and the overall
    totals: what `server.py --list` prints."""
    lines, totals, tracks = [], [0, 0, 0, 0], {}
    for item in app.list_sessions():
        tracks.setdefault(item["track"], []).append(item)
    for label, items in tracks.items():
        rows, sub = [], [0, 0, 0]
        for item in items:
            if item.get("error"):
                rows.append("  %-36s %s" % (item["id"], item["error"]))
                continue
            s = app.read_session(item["id"])
            nq, np_ = len(s["questions"]), sum(len(q["parts"]) for q in s["questions"])
            rows.append("  %-36s %4s min %3d question%s %3d part%s  %s"
                        % (item["id"], format(s["minutes"], "g"), nq, " " if nq == 1 else "s", np_, " " if np_ == 1 else "s",
                           s["title"]))
            sub = [sub[0] + s["minutes"], sub[1] + nq, sub[2] + np_]
        lines.append("%s: %d session%s, %s minutes, %d questions, %d parts" % (label, len(items), "" if len(items) == 1 else "s",
                                                                             format(sub[0], "g"), sub[1], sub[2]))
        lines.extend(rows)
        totals = [totals[0] + len(items), totals[1] + sub[0], totals[2] + sub[1], totals[3] + sub[2]]
    lines.append("In all: %d sessions, %s questions, %s parts, %s minutes" % (totals[0], format(totals[2], ","), format(totals[3], ","),
                                                                            format(totals[1], ",g")))
    return lines


def say(text):
    """Print a line even when the terminal has gone away (closing its window sends SIGHUP, and writes then fail)."""
    try:
        print(text, flush=True)
    except (OSError, ValueError):
        pass


# The signals that stop the server cleanly, as Ctrl+C does: SIGTERM from kill, SIGHUP when the terminal is closed.
STOP_SIGNALS = tuple(getattr(signal, name) for name in ("SIGTERM", "SIGHUP") if hasattr(signal, name))
PORT_TAKEN = "Port %d is already in use. Another copy may be running: stop it, or choose another port with --port."


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Mock interviewer: serve the timed mock-interview screen on this computer only (127.0.0.1).",
        epilog="It runs the Python typed into the page as you, with no sandbox. Do not expose the port to other machines.")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT,
                        help="port to listen on (default %d; 0 picks a free one)" % DEFAULT_PORT)
    parser.add_argument("--data-dir", type=Path, metavar="DIR",
                        help="where attempts/ and reviews/ are kept (default: userdata/ next to this script)")
    parser.add_argument("--demo", action="store_true",
                        help="show the sample attempts and reviews in demo/ (read-only); new attempts go to a "
                             "temporary folder that is removed on exit")
    parser.add_argument("--editor", choices=EDITORS, default="plain",
                        help="plain: the built-in code box, no third-party script (default). "
                             "monaco: load the Monaco editor from cdnjs.cloudflare.com")
    parser.add_argument("--list", action="store_true",
                        help="print the sessions by track, with minutes, questions and parts, and exit")
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535:
        parser.error("--port must be between 0 and 65535")
    if args.demo and args.data_dir:
        parser.error("--demo keeps new attempts in a temporary folder; do not combine it with --data-dir")
    for needed in (HERE / "index.html", HERE / "sessions"):
        if not needed.exists():
            print("Cannot start: %s is missing next to server.py." % needed.name, file=sys.stderr)
            return 1
    if args.list:
        text = "\n".join(session_table(App(HERE, user_dir=args.data_dir)))
        try:
            print(text)
        except UnicodeEncodeError:  # a console that can't show the curly quotes in some titles
            print(text.encode("ascii", "replace").decode("ascii"))
        return 0
    if args.data_dir and args.data_dir.exists() and not args.data_dir.is_dir():
        parser.error("--data-dir %s is a file, not a folder" % args.data_dir)
    if args.demo and not (HERE / "demo").is_dir():
        print("Cannot start in demo mode: there is no demo/ folder next to server.py.", file=sys.stderr)
        return 1

    scratch = tempfile.mkdtemp(prefix="mock-interviewer-demo-") if args.demo else None
    previous = {}  # signal handlers to put back on the way out
    try:
        app = App(HERE, user_dir=scratch or args.data_dir, demo=args.demo, editor=args.editor)
        if args.port and port_answers(args.port):
            print(PORT_TAKEN % args.port, file=sys.stderr)
            return 1
        try:
            srv = Server(app, args.port)
        except OSError as e:
            if e.errno == errno.EADDRINUSE:
                print(PORT_TAKEN % args.port, file=sys.stderr)
            else:
                print("Could not listen on 127.0.0.1:%d: %s" % (args.port, e), file=sys.stderr)
            return 1
        port = srv.server_address[1]
        print("Mock interviewer: http://127.0.0.1:%d/#t=%s  (Ctrl+C to stop)" % (port, app.token), flush=True)
        print("Open that address: the part after #t= is this run's key, and the page needs it.", flush=True)
        if args.demo:
            print("Demo mode: sample attempts and reviews come from demo/. New attempts are kept in a temporary folder "
                  "and removed on exit.", flush=True)
        if args.editor == "monaco":
            print("Editor: Monaco, loaded from cdnjs.cloudflare.com. That is a third-party script on a page that can "
                  "run code.", flush=True)
        missing = sum(1 for item in app.list_sessions() if item.get("dataMissing"))
        if missing:
            print("Note: %d session%s practice data that has not been built. %s"
                  % (missing, " needs" if missing == 1 else "s need", BUILD_HINT), flush=True)
        if importlib.util.find_spec("pandas") is None:
            print("Note: pandas is not installed for this Python, so Python parts that import it will fail. "
                  "Install the practice libraries with: " + pip_command(app.python), flush=True)

        def stop(signum, frame):
            raise KeyboardInterrupt

        for sig in STOP_SIGNALS:
            previous[sig] = signal.signal(sig, stop)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            say("\nStopped.")
        finally:
            for sig in STOP_SIGNALS + (signal.SIGINT,):  # a second Ctrl+C or signal must not cut the clean-up short
                previous.setdefault(sig, signal.getsignal(sig))
                signal.signal(sig, signal.SIG_IGN)
            srv.server_close()
            stopped = LIVE_RUNS.stop_all()  # runs have their own process session, so nothing else would stop them
            if stopped:
                say("Stopped %d Python run%s that %s still going." % (stopped, "" if stopped == 1 else "s",
                                                                      "was" if stopped == 1 else "were"))
        return 0
    finally:
        if scratch:
            shutil.rmtree(scratch, ignore_errors=True)
        for sig, handler in previous.items():
            if handler is not None:
                signal.signal(sig, handler)

if __name__ == "__main__":
    sys.exit(main())
